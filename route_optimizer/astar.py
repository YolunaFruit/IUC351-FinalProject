"""Find a road path with A*.

Inputs:
- node, edge, and condition lists are passed to build_graph()
- a graph, start node, goal node, and cost mode are passed to astar_search()

Output:
- a dictionary containing the path, travel time, distance, search count,
  runtime, and whether the destination was reachable
"""

import heapq
import math
import time


# Method Description:
#   Converts the road-data lists into a graph that A* can search.
# Gets:
#   Lists of nodes, directed edges, and optional road conditions.
# Inputs:
#   nodes, edges, conditions
# Outputs:
#   A graph dictionary containing the nodes, neighboring edges, and fastest speed.
def build_graph(nodes, edges, conditions=None):
    node_lookup = {node["node_id"]: node for node in nodes}
    adjacency = {node_id: [] for node_id in node_lookup}

    condition_lookup = {}
    for condition in conditions or []:
        key = (condition["from_node"], condition["to_node"])
        condition_lookup[key] = condition

    for original_edge in edges:
        edge = dict(original_edge)
        key = (edge["from_node"], edge["to_node"])
        condition = condition_lookup.get(key, {})

        if condition.get("status") == "closed":
            continue

        edge["traffic_multiplier"] = condition.get("traffic_multiplier", 1.0)
        adjacency[edge["from_node"]].append(edge)

    fastest_speed = max(edge["speed_kph"] for edge in edges)
    return {
        "nodes": node_lookup,
        "adjacency": adjacency,
        "fastest_speed_mps": fastest_speed * 1000 / 3600,
    }


# Method Description:
#   Estimates the straight-line distance between two coordinates.
# Gets:
#   Two node dictionaries containing latitude and longitude.
# Inputs:
#   node_a, node_b
# Outputs:
#   Estimated distance in meters as a number.
def straight_line_distance(node_a, node_b):
    north_south = (node_a["latitude"] - node_b["latitude"]) * 111_000
    east_west = (node_a["longitude"] - node_b["longitude"]) * 85_000
    return math.hypot(north_south, east_west)


# Method Description:
#   Estimates the remaining cost from the current node to the goal.
# Gets:
#   The graph, current node ID, goal node ID, and selected cost mode.
# Inputs:
#   graph, current, goal, cost_mode
# Outputs:
#   Estimated remaining distance or travel time.
def heuristic(graph, current, goal, cost_mode):
    distance = straight_line_distance(
        graph["nodes"][current], graph["nodes"][goal]
    )
    if cost_mode == "distance":
        return distance
    return distance / graph["fastest_speed_mps"]


# Method Description:
#   Finds the cost of traveling across one road edge.
# Gets:
#   One edge dictionary and the selected cost mode.
# Inputs:
#   edge, cost_mode
# Outputs:
#   Edge distance or traffic-adjusted travel time.
def edge_cost(edge, cost_mode):
    if cost_mode == "distance":
        return edge["distance_m"]
    return edge["base_time_s"] * edge["traffic_multiplier"]


# Method Description:
#   Uses A* to find a lowest-cost path from a start node to a goal node.
# Gets:
#   A prepared graph, start node ID, goal node ID, and optional cost mode.
# Inputs:
#   graph, start, goal, cost_mode
# Outputs:
#   A dictionary containing the route, time, distance, expanded nodes, and runtime.
def astar_search(graph, start, goal, cost_mode="travel_time"):
    start_time = time.perf_counter()

    if cost_mode not in {"travel_time", "distance"}:
        raise ValueError("cost_mode must be 'travel_time' or 'distance'")

    # Each item is: estimated total cost, current cost, and node ID.
    frontier = [(heuristic(graph, start, goal, cost_mode), 0.0, start)]
    best_cost = {start: 0.0}
    came_from = {}
    nodes_expanded = 0

    while frontier:
        _, current_cost, current = heapq.heappop(frontier)

        if current_cost > best_cost[current]:
            continue

        if current == goal:
            path_nodes = [goal]
            path_edges = []

            while current != start:
                previous, used_edge = came_from[current]
                path_nodes.append(previous)
                path_edges.append(used_edge)
                current = previous

            path_nodes.reverse()
            path_edges.reverse()

            total_time = sum(
                edge["base_time_s"] * edge["traffic_multiplier"]
                for edge in path_edges
            )
            total_distance = sum(edge["distance_m"] for edge in path_edges)

            return {
                "status": "success",
                "path_nodes": path_nodes,
                "path_edges": [
                    [edge["from_node"], edge["to_node"]]
                    for edge in path_edges
                ],
                "travel_time_s": round(total_time, 3),
                "distance_m": round(total_distance, 3),
                "nodes_expanded": nodes_expanded,
                "runtime_ms": round((time.perf_counter() - start_time) * 1000, 3),
            }

        nodes_expanded += 1

        for edge in graph["adjacency"][current]:
            neighbor = edge["to_node"]
            new_cost = current_cost + edge_cost(edge, cost_mode)

            if new_cost < best_cost.get(neighbor, math.inf):
                best_cost[neighbor] = new_cost
                came_from[neighbor] = (current, edge)
                estimated_total = new_cost + heuristic(
                    graph, neighbor, goal, cost_mode
                )
                heapq.heappush(frontier, (estimated_total, new_cost, neighbor))

    return {
        "status": "unreachable",
        "path_nodes": [],
        "path_edges": [],
        "travel_time_s": None,
        "distance_m": None,
        "nodes_expanded": nodes_expanded,
        "runtime_ms": round((time.perf_counter() - start_time) * 1000, 3),
    }

