import math
import sys

from bloomington_demo import get_dataset
from route_optimizer import Pathfinder, build_graph, build_handoff
from route_optimizer.astar import straight_line_distance

METERS_TO_MILES = 1609.344

def get_locs():
    locs = []
    i = 0
    while True:
        loc = input(f"Location {i}: ").strip()
        i += 1
        if loc == "":
            break
        lat = float(loc[:loc.find(",")])
        lon = float(loc[loc.find(",") + 1:])
        locs.append((lat, lon))
    return locs

def locs_to_vertices(coords, vertices):
    locations = []
    for i in range(len(coords)):
        loc = {
            "location_id": i,
            "latitude": coords[i][0],
            "longitude": coords[i][1]
        }

        min_dist = math.inf
        min_vertex = None
        for v in vertices:
            dist = straight_line_distance(v, loc)
            if dist < min_dist:
                min_dist = dist
                min_vertex = v["node_id"]

        loc["node_id"] = min_vertex
        locations.append(loc)
    return locations

def path_to_str(path):
    str_path = str(path[0])
    for i in range(1, len(path)):
        str_path += f" -> {path[i]}"
    return str_path

def main():
    print("Format: lat, lon")
    print("Press enter with empty location to submit list.")
    print("Note: Coordinates must be within Bloomington, IN area.")
    print()
    cost = 'travel_time'
    if len(sys.argv) > 1 and sys.argv[1] == "-d":
        cost = 'distance'
    dataset = get_dataset()
    coords = get_locs()
    locations = locs_to_vertices(coords, dataset["nodes"])
    graph = build_graph(dataset["nodes"], dataset["edges"])
    handoff = build_handoff(graph, locations, cost_mode=cost)

    pathfinder = Pathfinder(handoff["cost_matrix"])
    path = pathfinder.local_search()

    print()
    print("Best path found:")
    for i in range(len(path)):
        loc = locations[path[i]]
        print(f" {i}. Location #{loc['location_id']} ({loc['latitude']}, {loc['longitude']})")

    for i in range(3):
        print()
        if i == 0:
            print("Greedy search initial candidate:")
            test_path = pathfinder.greedy_search_path
        elif i == 1:
            print("First local search iteration:")
            test_path = pathfinder.init_local_search_path
        else:
            print("Local search with random restarts:")
            test_path = path

        path_cost = pathfinder.total_path_cost(test_path)
        if cost == 'distance':
            cost_str = f"{path_cost / METERS_TO_MILES:.2f} miles"
        else:
            cost_str = f"{int(path_cost // 60)} minutes, {int(path_cost % 60)} seconds"
        print(" Path:", path_to_str(test_path))
        print(" Cost:", cost_str)


if __name__ == "__main__":
    main()
