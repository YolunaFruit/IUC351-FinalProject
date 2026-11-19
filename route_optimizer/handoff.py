"""Create the data that Jerrod's delivery-order code will use.

Inputs:
- the road graph, location list, and selected cost mode

Output:
- a dictionary containing the location order, cost matrix, and saved paths
- write_handoff_json() can save that dictionary as a JSON file
"""

import json

from .astar import astar_search


# Method Description:
#   Runs A* between every pair of locations and prepares Jerrod's data.
# Gets:
#   The road graph, delivery-location list, and optional cost mode.
# Inputs:
#   graph, locations, cost_mode
# Outputs:
#   A dictionary containing the location order, cost matrix, and saved paths.
def build_handoff(graph, locations, cost_mode="travel_time"):
    location_order = [location["location_id"] for location in locations]
    location_nodes = {
        location["location_id"]: location["node_id"]
        for location in locations
    }

    cost_matrix = []
    path_lookup = {}

    for from_location in location_order:
        row = []

        for to_location in location_order:
            result = astar_search(
                graph,
                location_nodes[from_location],
                location_nodes[to_location],
                cost_mode,
            )

            path_lookup[f"{from_location}->{to_location}"] = result

            if cost_mode == "distance":
                row.append(result["distance_m"])
            else:
                row.append(result["travel_time_s"])

        cost_matrix.append(row)

    return {
        "cost_mode": cost_mode,
        "cost_unit": "seconds" if cost_mode == "travel_time" else "meters",
        "location_order": location_order,
        "cost_matrix": cost_matrix,
        "path_lookup": path_lookup,
    }


# Method Description:
#   Saves the completed handoff dictionary as a JSON file.
# Gets:
#   The handoff dictionary and the desired file path.
# Inputs:
#   handoff, output_path
# Outputs:
#   Creates a JSON file; it does not return a value.
def write_handoff_json(handoff, output_path):
    with open(output_path, "w", encoding="utf-8") as output_file:
        json.dump(handoff, output_file, indent=2)

