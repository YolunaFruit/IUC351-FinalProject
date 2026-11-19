"""Run the example pathfinding program.

Input:
- the example nodes, roads, locations, and road conditions in sample_data.py

Output:
- normal and changed routes printed in the terminal
- jerrod_handoff_sample.json containing the cost matrix and saved paths
"""

from pathlib import Path

from route_optimizer import astar_search, build_graph, build_handoff, write_handoff_json
from route_optimizer.sample_data import (
    DYNAMIC_CONDITIONS,
    EDGES,
    LOCATIONS,
    NODES,
    NORMAL_CONDITIONS,
)


def describe(label, result):
    print(f"\n{label}")
    print(f"  status: {result['status']}")
    print(f"  path: {' -> '.join(result['path_nodes'])}")
    print(f"  travel time: {result['travel_time_s']} seconds")
    print(f"  distance: {result['distance_m']} meters")
    print(f"  nodes expanded: {result['nodes_expanded']}")


def main():
    normal_graph = build_graph(NODES, EDGES, NORMAL_CONDITIONS)
    changed_graph = build_graph(NODES, EDGES, DYNAMIC_CONDITIONS)

    normal_route = astar_search(normal_graph, "n0", "n3")
    changed_route = astar_search(changed_graph, "n0", "n3")
    describe("Normal depot-to-campus route", normal_route)
    describe("Route after closure and congestion", changed_route)

    handoff = build_handoff(normal_graph, LOCATIONS)
    output_path = Path(__file__).with_name("jerrod_handoff_sample.json")
    write_handoff_json(handoff, output_path)
    print(f"\nWrote Jerrod's sample handoff to: {output_path}")
    print(f"Location order: {handoff['location_order']}")
    print("Directed travel-time matrix (seconds):")
    for row in handoff["cost_matrix"]:
        print(" ", row)


if __name__ == "__main__":
    main()

