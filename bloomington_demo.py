"""Create the December 3 Bloomington pathfinding handoff.

Inputs:
- real Bloomington roads downloaded through OSMnx/OpenStreetMap
- five Bloomington depot and delivery locations

Outputs:
- data/bloomington_dataset.json
- data/bloomington_handoff.json
- data/bloomington_conditions.json
- data/bloomington_handoff_changed.json
"""

import gzip
import json
from pathlib import Path

from route_optimizer import build_graph, build_handoff, write_handoff_json, Pathfinder
from route_optimizer.bloomington_data import (
    download_bloomington_dataset,
    load_dataset,
    save_dataset,
)


DATA_FOLDER = Path(__file__).with_name("data")
DATASET_PATH = DATA_FOLDER / "bloomington_dataset.json"
PACKAGED_DATASET_PATH = Path(__file__).with_name("bloomington_dataset.json.gz")
HANDOFF_PATH = DATA_FOLDER / "bloomington_handoff.json"
CONDITIONS_PATH = DATA_FOLDER / "bloomington_conditions.json"
CHANGED_HANDOFF_PATH = DATA_FOLDER / "bloomington_handoff_changed.json"


# Method Description:
#   Uses saved or packaged Bloomington roads, or downloads them if needed.
# Gets:
#   The dataset paths stored above.
# Inputs:
#   None
# Outputs:
#   The Bloomington dataset dictionary.
def get_dataset():
    DATA_FOLDER.mkdir(exist_ok=True)

    if DATASET_PATH.exists():
        return load_dataset(DATASET_PATH)

    if PACKAGED_DATASET_PATH.exists():
        with gzip.open(PACKAGED_DATASET_PATH, "rt", encoding="utf-8") as road_file:
            return json.load(road_file)

    dataset = download_bloomington_dataset()
    save_dataset(dataset, DATASET_PATH)
    return dataset


# Method Description:
#   Creates one closure and one congestion example from a calculated path.
# Gets:
#   One successful A* path result.
# Inputs:
#   path_result
# Outputs:
#   A list of road-condition changes.
def create_demo_conditions(path_result):
    path_edges = path_result["path_edges"]
    if len(path_edges) < 2:
        raise ValueError("The selected route is too short for the conditions demo")

    first_edge = path_edges[0]
    middle_edge = path_edges[len(path_edges) // 2]

    return [
        {
            "from_node": first_edge[0],
            "to_node": first_edge[1],
            "status": "open",
            "traffic_multiplier": 1.75,
        },
        {
            "from_node": middle_edge[0],
            "to_node": middle_edge[1],
            "status": "closed",
            "traffic_multiplier": 1.0,
        },
    ]


# Method Description:
#   Prints a short comparison of a normal route and changed route.
# Gets:
#   Two handoff dictionaries and a from/to location pair.
# Inputs:
#   normal_handoff, changed_handoff, from_location, to_location
# Outputs:
#   A comparison printed in the terminal; no returned value.
def print_comparison(
    normal_handoff,
    changed_handoff,
    from_location,
    to_location,
):
    key = f"{from_location}->{to_location}"
    normal = normal_handoff["path_lookup"][key]
    changed = changed_handoff["path_lookup"][key]

    print(f"\nRoute comparison: {key}")
    print(f"Normal time:  {normal['travel_time_s']} seconds")
    print(f"Changed time: {changed['travel_time_s']} seconds")
    print(f"Normal nodes:  {len(normal['path_nodes'])}")
    print(f"Changed nodes: {len(changed['path_nodes'])}")


# Method Description:
#   Runs the full Bloomington data, A*, matrix, and conditions demonstration.
# Gets:
#   The downloaded or saved Bloomington dataset.
# Inputs:
#   None
# Outputs:
#   Four JSON files plus a terminal summary.
def main():
    dataset = get_dataset()
    nodes = dataset["nodes"]
    edges = dataset["edges"]
    locations = dataset["locations"]

    print(f"Road nodes: {len(nodes)}")
    print(f"Directed road edges: {len(edges)}")
    print(f"Delivery locations: {len(locations)}")

    normal_graph = build_graph(nodes, edges)
    normal_handoff = build_handoff(normal_graph, locations)
    write_handoff_json(normal_handoff, HANDOFF_PATH)

    example_key = "depot->college_mall"
    normal_example = normal_handoff["path_lookup"][example_key]
    conditions = create_demo_conditions(normal_example)
    CONDITIONS_PATH.write_text(json.dumps(conditions, indent=2), encoding="utf-8")

    changed_graph = build_graph(nodes, edges, conditions)
    changed_handoff = build_handoff(changed_graph, locations)
    write_handoff_json(changed_handoff, CHANGED_HANDOFF_PATH)

    print_comparison(
        normal_handoff,
        changed_handoff,
        "depot",
        "college_mall",
    )
    print(f"\nNormal handoff:  {HANDOFF_PATH}")
    print(f"Changed handoff: {CHANGED_HANDOFF_PATH}")
    print("These handoff files are ready for Jerrod's optimization code.")

    for label, handoff in [("Normal", normal_handoff), ("Changed", changed_handoff)]:
        pf = Pathfinder(handoff["cost_matrix"])
        route = pf.local_search()
        names = [handoff["location_order"][i] for i in route]
        print(f"{label} optimized order ({pf.total_path_cost(route):.1f}s): {' -> '.join(names)}")


if __name__ == "__main__":
    main()

