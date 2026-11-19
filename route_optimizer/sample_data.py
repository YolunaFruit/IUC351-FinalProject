"""Store the example data used by the pathfinding program.

Input:
- none; this file temporarily stores hand-written example data

Output:
- NODES, EDGES, LOCATIONS, NORMAL_CONDITIONS, and DYNAMIC_CONDITIONS lists

The coordinates and road times are examples, not verified Bloomington data.
"""

NODES = [
    {"node_id": "n0", "latitude": 39.1650, "longitude": -86.5350},
    {"node_id": "n1", "latitude": 39.1650, "longitude": -86.5300},
    {"node_id": "n2", "latitude": 39.1650, "longitude": -86.5250},
    {"node_id": "n3", "latitude": 39.1700, "longitude": -86.5200},
    {"node_id": "n4", "latitude": 39.1600, "longitude": -86.5000},
    {"node_id": "n5", "latitude": 39.1700, "longitude": -86.5300},
]


# Method Description:
#   Creates one directed road edge and calculates its normal travel time.
# Gets:
#   Starting node, ending node, distance, speed, and optional one-way value.
# Inputs:
#   from_node, to_node, distance_m, speed_kph, one_way
# Outputs:
#   An edge dictionary used in the EDGES list.
def _edge(from_node, to_node, distance_m, speed_kph, one_way=False):
    base_time_s = distance_m / (speed_kph * 1000.0 / 3600.0)
    return {
        "from_node": from_node,
        "to_node": to_node,
        "distance_m": float(distance_m),
        "speed_kph": float(speed_kph),
        "base_time_s": round(base_time_s, 3),
        "one_way": bool(one_way),
    }


EDGES = [
    _edge("n0", "n1", 600, 40),
    _edge("n1", "n0", 700, 35),
    _edge("n0", "n2", 1500, 30),
    _edge("n2", "n0", 1600, 30),
    _edge("n1", "n2", 500, 30),
    _edge("n2", "n1", 500, 30),
    _edge("n2", "n3", 900, 35),
    _edge("n3", "n2", 900, 35),
    _edge("n1", "n4", 3500, 50),
    _edge("n4", "n1", 3500, 45),
    _edge("n3", "n4", 2800, 45),
    _edge("n4", "n3", 2800, 45),
    _edge("n3", "n5", 1200, 30),
    _edge("n5", "n3", 1200, 30),
    _edge("n4", "n5", 3500, 40),
    _edge("n5", "n4", 3500, 40),
    _edge("n0", "n5", 1600, 35),
    _edge("n5", "n0", 1700, 35),
    # This directed edge has no matching n5 -> n2 edge and tests one-way data.
    _edge("n2", "n5", 1000, 30, one_way=True),
]

LOCATIONS = [
    {
        "location_id": "depot",
        "name": "Sample Delivery Depot",
        "node_id": "n0",
        "location_type": "depot",
    },
    {
        "location_id": "campus",
        "name": "Sample Campus Stop",
        "node_id": "n3",
        "location_type": "delivery",
    },
    {
        "location_id": "mall",
        "name": "Sample Mall Stop",
        "node_id": "n4",
        "location_type": "delivery",
    },
    {
        "location_id": "restaurant",
        "name": "Sample Restaurant Stop",
        "node_id": "n5",
        "location_type": "delivery",
    },
]

# Empty means every edge is open and has traffic multiplier 1.0.
NORMAL_CONDITIONS = []

# Example change set used by the demo and tests.
DYNAMIC_CONDITIONS = [
    {
        "from_node": "n1",
        "to_node": "n2",
        "status": "closed",
        "traffic_multiplier": 1.0,
    },
    {
        "from_node": "n0",
        "to_node": "n2",
        "status": "open",
        "traffic_multiplier": 2.0,
    },
]

