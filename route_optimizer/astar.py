"""A* over a small directed road graph using only Python's standard library."""

from __future__ import annotations

import heapq
import math
import time
from itertools import count


EARTH_RADIUS_M = 6_371_000.0
VALID_COST_MODES = {"travel_time", "distance"}


def haversine_m(latitude_1, longitude_1, latitude_2, longitude_2):
    """Return straight-line great-circle distance in meters."""
    lat_1 = math.radians(latitude_1)
    lat_2 = math.radians(latitude_2)
    delta_lat = lat_2 - lat_1
    delta_lon = math.radians(longitude_2 - longitude_1)
    value = (
        math.sin(delta_lat / 2.0) ** 2
        + math.cos(lat_1) * math.cos(lat_2) * math.sin(delta_lon / 2.0) ** 2
    )
    return 2.0 * EARTH_RADIUS_M * math.asin(math.sqrt(value))


class RoadGraph:
    """Validated directed graph built from the team's agreed list format."""

    def __init__(self, nodes, edges, conditions=None):
        self.nodes = {node["node_id"]: dict(node) for node in nodes}
        if len(self.nodes) != len(nodes):
            raise ValueError("node_id values must be unique")

        self.adjacency = {node_id: [] for node_id in self.nodes}
        self.edges = []
        for raw_edge in edges:
            edge = dict(raw_edge)
            start = edge["from_node"]
            goal = edge["to_node"]
            if start not in self.nodes or goal not in self.nodes:
                raise ValueError(f"edge {start!r}->{goal!r} references an unknown node")
            if edge["distance_m"] < 0 or edge["base_time_s"] < 0:
                raise ValueError("edge distance and travel time must be nonnegative")
            if edge["speed_kph"] <= 0:
                raise ValueError("edge speed_kph must be positive")
            self.edges.append(edge)
            self.adjacency[start].append(edge)

        self.max_speed_mps = max(
            edge["speed_kph"] * 1000.0 / 3600.0 for edge in self.edges
        )
        self.conditions = self._index_conditions(conditions or [])

    def _index_conditions(self, conditions):
        indexed = {}
        for raw_condition in conditions:
            condition = dict(raw_condition)
            pair = (condition["from_node"], condition["to_node"])
            status = condition.get("status", "open")
            multiplier = float(condition.get("traffic_multiplier", 1.0))
            if status not in {"open", "closed"}:
                raise ValueError("condition status must be 'open' or 'closed'")
            if multiplier <= 0:
                raise ValueError("traffic_multiplier must be positive")
            condition["status"] = status
            condition["traffic_multiplier"] = multiplier
            indexed[pair] = condition
        return indexed

    def neighbors(self, node_id):
        """Yield edges leaving node_id that are currently open."""
        for edge in self.adjacency[node_id]:
            condition = self.conditions.get((edge["from_node"], edge["to_node"]), {})
            if condition.get("status", "open") != "closed":
                yield edge

    def edge_cost(self, edge, cost_mode):
        if cost_mode == "distance":
            return float(edge["distance_m"])
        condition = self.conditions.get((edge["from_node"], edge["to_node"]), {})
        multiplier = float(condition.get("traffic_multiplier", 1.0))
        return float(edge["base_time_s"]) * multiplier

    def heuristic(self, node_id, goal_id, cost_mode):
        current = self.nodes[node_id]
        goal = self.nodes[goal_id]
        straight_line_m = haversine_m(
            current["latitude"],
            current["longitude"],
            goal["latitude"],
            goal["longitude"],
        )
        if cost_mode == "distance":
            return straight_line_m
        return straight_line_m / self.max_speed_mps

    def path_totals(self, path_edges):
        total_distance_m = 0.0
        total_travel_time_s = 0.0
        for edge in path_edges:
            total_distance_m += float(edge["distance_m"])
            total_travel_time_s += self.edge_cost(edge, "travel_time")
        return total_distance_m, total_travel_time_s


def _public_result(
    status,
    path_nodes,
    path_edges,
    travel_time_s,
    distance_m,
    nodes_expanded,
    runtime_ms,
):
    return {
        "status": status,
        "path_nodes": path_nodes,
        "path_edges": [
            [edge["from_node"], edge["to_node"]] for edge in path_edges
        ],
        "travel_time_s": (
            None if travel_time_s is None else round(float(travel_time_s), 3)
        ),
        "distance_m": None if distance_m is None else round(float(distance_m), 3),
        "nodes_expanded": int(nodes_expanded),
        "runtime_ms": round(float(runtime_ms), 3),
    }


def astar_search(graph, start_node, goal_node, cost_mode="travel_time"):
    """Find a lowest-cost path and return the documented handoff dictionary."""
    started = time.perf_counter()
    if cost_mode not in VALID_COST_MODES:
        raise ValueError(f"cost_mode must be one of {sorted(VALID_COST_MODES)}")
    if start_node not in graph.nodes:
        raise KeyError(f"unknown start node: {start_node}")
    if goal_node not in graph.nodes:
        raise KeyError(f"unknown goal node: {goal_node}")

    if start_node == goal_node:
        return _public_result(
            "success", [start_node], [], 0.0, 0.0, 0, 0.0
        )

    sequence = count()
    frontier = []
    heapq.heappush(
        frontier,
        (
            graph.heuristic(start_node, goal_node, cost_mode),
            0.0,
            next(sequence),
            start_node,
        ),
    )
    best_cost = {start_node: 0.0}
    parent = {}
    nodes_expanded = 0

    while frontier:
        _, current_cost, _, current = heapq.heappop(frontier)
        if current_cost > best_cost.get(current, math.inf):
            continue

        if current == goal_node:
            path_nodes = [current]
            private_edges = []
            while current != start_node:
                previous, edge = parent[current]
                private_edges.append(edge)
                path_nodes.append(previous)
                current = previous
            path_nodes.reverse()
            private_edges.reverse()
            distance_m, travel_time_s = graph.path_totals(private_edges)
            runtime_ms = (time.perf_counter() - started) * 1000.0
            return _public_result(
                "success",
                path_nodes,
                private_edges,
                travel_time_s,
                distance_m,
                nodes_expanded,
                runtime_ms,
            )

        nodes_expanded += 1
        for edge in graph.neighbors(current):
            neighbor = edge["to_node"]
            candidate_cost = current_cost + graph.edge_cost(edge, cost_mode)
            if candidate_cost < best_cost.get(neighbor, math.inf):
                best_cost[neighbor] = candidate_cost
                parent[neighbor] = (current, edge)
                priority = candidate_cost + graph.heuristic(
                    neighbor, goal_node, cost_mode
                )
                heapq.heappush(
                    frontier,
                    (priority, candidate_cost, next(sequence), neighbor),
                )

    runtime_ms = (time.perf_counter() - started) * 1000.0
    return _public_result(
        "unreachable", [], [], None, None, nodes_expanded, runtime_ms
    )

