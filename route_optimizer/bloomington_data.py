"""Download Bloomington roads and convert them into our project data format.

Inputs:
- a center point, download distance, and list of Bloomington locations

Outputs:
- node, edge, and location lists that can be passed to build_graph()

OSMnx is only used to obtain and prepare OpenStreetMap data. Our own A*
implementation still calculates every route.
"""

import json
from datetime import datetime, timezone


BLOOMINGTON_CENTER = (39.1667, -86.5347)

DEFAULT_LOCATIONS = [
    {
        "location_id": "depot",
        "name": "Downtown Bloomington Depot",
        "latitude": 39.1662,
        "longitude": -86.5332,
        "location_type": "depot",
    },
    {
        "location_id": "sample_gates",
        "name": "IU Sample Gates",
        "latitude": 39.16656,
        "longitude": -86.52660,
        "location_type": "delivery",
    },
    {
        "location_id": "mother_bears",
        "name": "Mother Bear's Pizza Campus",
        "latitude": 39.1643,
        "longitude": -86.5135,
        "location_type": "delivery",
    },
    {
        "location_id": "college_mall",
        "name": "College Mall",
        "latitude": 39.16139,
        "longitude": -86.49583,
        "location_type": "delivery",
    },
    {
        "location_id": "memorial_stadium",
        "name": "IU Memorial Stadium",
        "latitude": 39.1809,
        "longitude": -86.5256,
        "location_type": "delivery",
    },
]

LOCAL_SPEEDS_KPH = {
    "motorway": 95,
    "trunk": 80,
    "primary": 55,
    "secondary": 45,
    "tertiary": 40,
    "residential": 30,
    "living_street": 15,
    "service": 20,
    "unclassified": 30,
}


# Method Description:
#   Converts an OSMnx road graph into the lists used by our own A* code.
# Gets:
#   An OSMnx MultiDiGraph containing road nodes and directed road edges.
# Inputs:
#   osm_graph
# Outputs:
#   Two lists: nodes and edges.
def convert_osmnx_graph(osm_graph):
    nodes = []
    for node_id, node_data in osm_graph.nodes(data=True):
        nodes.append(
            {
                "node_id": int(node_id),
                "latitude": float(node_data["y"]),
                "longitude": float(node_data["x"]),
            }
        )

    edges = []
    for from_node, to_node, edge_key, edge_data in osm_graph.edges(
        keys=True, data=True
    ):
        edges.append(
            {
                "edge_id": f"{from_node}-{to_node}-{edge_key}",
                "from_node": int(from_node),
                "to_node": int(to_node),
                "distance_m": round(float(edge_data["length"]), 3),
                "speed_kph": round(float(edge_data["speed_kph"]), 3),
                "base_time_s": round(float(edge_data["travel_time"]), 3),
                "one_way": bool(edge_data.get("oneway", False)),
                "road_name": str(edge_data.get("name", "Unnamed road")),
            }
        )

    return nodes, edges


# Method Description:
#   Matches each delivery location to its nearest drivable road node.
# Gets:
#   The original OSMnx graph and the location definitions.
# Inputs:
#   osm_graph, location_definitions
# Outputs:
#   A location list containing the graph node ID for each place.
def match_locations(osm_graph, location_definitions):
    import osmnx as ox

    locations = []
    for location in location_definitions:
        node_id = ox.distance.nearest_nodes(
            osm_graph,
            X=location["longitude"],
            Y=location["latitude"],
        )
        locations.append(
            {
                "location_id": location["location_id"],
                "name": location["name"],
                "node_id": int(node_id),
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "location_type": location["location_type"],
            }
        )

    return locations


# Method Description:
#   Downloads the drivable Bloomington road network from OpenStreetMap.
# Gets:
#   A center coordinate, distance in meters, and location definitions.
# Inputs:
#   center, distance_m, location_definitions
# Outputs:
#   A dataset dictionary containing nodes, edges, locations, and metadata.
def download_bloomington_dataset(
    center=BLOOMINGTON_CENTER,
    distance_m=6500,
    location_definitions=DEFAULT_LOCATIONS,
):
    import osmnx as ox

    ox.settings.use_cache = True
    ox.settings.cache_folder = "cache"

    osm_graph = ox.graph.graph_from_point(
        center,
        dist=distance_m,
        network_type="drive",
        simplify=True,
        retain_all=False,
    )
    osm_graph = ox.routing.add_edge_speeds(
        osm_graph,
        hwy_speeds=LOCAL_SPEEDS_KPH,
        fallback=30,
    )
    osm_graph = ox.routing.add_edge_travel_times(osm_graph)

    nodes, edges = convert_osmnx_graph(osm_graph)
    locations = match_locations(osm_graph, location_definitions)

    return {
        "metadata": {
            "source": "OpenStreetMap contributors",
            "downloaded_utc": datetime.now(timezone.utc).isoformat(),
            "center": list(center),
            "distance_m": distance_m,
        },
        "nodes": nodes,
        "edges": edges,
        "locations": locations,
    }


# Method Description:
#   Saves a downloaded Bloomington dataset so it can be reused offline.
# Gets:
#   The dataset dictionary and desired output path.
# Inputs:
#   dataset, output_path
# Outputs:
#   Creates a JSON file; it does not return a value.
def save_dataset(dataset, output_path):
    with open(output_path, "w", encoding="utf-8") as output_file:
        json.dump(dataset, output_file, indent=2)


# Method Description:
#   Loads a previously saved Bloomington dataset.
# Gets:
#   The path of a dataset JSON file.
# Inputs:
#   input_path
# Outputs:
#   The saved dataset dictionary.
def load_dataset(input_path):
    with open(input_path, "r", encoding="utf-8") as input_file:
        return json.load(input_file)
