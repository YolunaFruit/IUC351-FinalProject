"""Build the directed cost matrix and path lookup given to Jerrod."""

from __future__ import annotations

import json
import math
from pathlib import Path

from .astar import astar_search


def build_handoff(graph, locations, cost_mode="travel_time"):
    """Run A* for every ordered location pair.

    The internal matrix uses math.inf for unreachable pairs.  The JSON writer
    converts infinity to null because JSON has no standard infinity value.
    """
    location_order = [location["location_id"] for location in locations]
    if len(location_order) != len(set(location_order)):
        raise ValueError("location_id values must be unique")

    location_nodes = {
        location["location_id"]: location["node_id"] for location in locations
    }
    for location_id, node_id in location_nodes.items():
        if node_id not in graph.nodes:
            raise ValueError(f"location {location_id!r} uses unknown node {node_id!r}")

    cost_matrix = []
    path_lookup = {}
    for from_id in location_order:
        matrix_row = []
        for to_id in location_order:
            result = astar_search(
                graph,
                location_nodes[from_id],
                location_nodes[to_id],
                cost_mode=cost_mode,
            )
            key = f"{from_id}->{to_id}"
            path_lookup[key] = result
            if result["status"] == "unreachable":
                matrix_row.append(math.inf)
            elif cost_mode == "distance":
                matrix_row.append(result["distance_m"])
            else:
                matrix_row.append(result["travel_time_s"])
        cost_matrix.append(matrix_row)

    return {
        "cost_mode": cost_mode,
        "cost_unit": "seconds" if cost_mode == "travel_time" else "meters",
        "location_order": location_order,
        "cost_matrix": cost_matrix,
        "path_lookup": path_lookup,
    }


def _json_compatible(value):
    if isinstance(value, float) and math.isinf(value):
        return None
    if isinstance(value, dict):
        return {key: _json_compatible(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_json_compatible(item) for item in value]
    return value


def write_handoff_json(handoff, output_path):
    """Write strict JSON; unreachable matrix cells become null."""
    path = Path(output_path)
    path.write_text(
        json.dumps(_json_compatible(handoff), indent=2, sort_keys=True),
        encoding="utf-8",
    )
    return path

