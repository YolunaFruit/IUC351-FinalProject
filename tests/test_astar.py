import math
import unittest

from route_optimizer import RoadGraph, astar_search, build_handoff
from route_optimizer.sample_data import (
    DYNAMIC_CONDITIONS,
    EDGES,
    LOCATIONS,
    NODES,
    NORMAL_CONDITIONS,
)


class AStarTests(unittest.TestCase):
    def setUp(self):
        self.graph = RoadGraph(NODES, EDGES, NORMAL_CONDITIONS)

    def test_normal_route_uses_best_three_edge_path(self):
        result = astar_search(self.graph, "n0", "n3")
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["path_nodes"], ["n0", "n1", "n2", "n3"])
        self.assertAlmostEqual(result["travel_time_s"], 206.571, places=3)
        self.assertEqual(result["distance_m"], 2000.0)

    def test_closure_and_congestion_change_the_route(self):
        changed_graph = RoadGraph(NODES, EDGES, DYNAMIC_CONDITIONS)
        result = astar_search(changed_graph, "n0", "n3")
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["path_nodes"], ["n0", "n5", "n3"])
        self.assertAlmostEqual(result["travel_time_s"], 308.571, places=3)

    def test_cost_matrix_is_directed(self):
        handoff = build_handoff(self.graph, LOCATIONS)
        order = handoff["location_order"]
        matrix = handoff["cost_matrix"]
        depot = order.index("depot")
        campus = order.index("campus")
        self.assertNotEqual(matrix[depot][campus], matrix[campus][depot])
        self.assertEqual(matrix[depot][depot], 0.0)
        self.assertEqual(len(matrix), len(LOCATIONS))
        self.assertTrue(all(len(row) == len(LOCATIONS) for row in matrix))

    def test_unreachable_result_uses_documented_status(self):
        isolated_nodes = NODES + [
            {"node_id": "isolated", "latitude": 39.1800, "longitude": -86.5400}
        ]
        graph = RoadGraph(isolated_nodes, EDGES, NORMAL_CONDITIONS)
        result = astar_search(graph, "n0", "isolated")
        self.assertEqual(result["status"], "unreachable")
        self.assertEqual(result["path_nodes"], [])
        self.assertIsNone(result["travel_time_s"])

    def test_handoff_uses_infinity_internally_for_unreachable_pair(self):
        isolated_nodes = NODES + [
            {"node_id": "isolated", "latitude": 39.1800, "longitude": -86.5400}
        ]
        isolated_locations = LOCATIONS + [
            {
                "location_id": "isolated_stop",
                "name": "Unreachable Test Stop",
                "node_id": "isolated",
                "location_type": "delivery",
            }
        ]
        graph = RoadGraph(isolated_nodes, EDGES, NORMAL_CONDITIONS)
        handoff = build_handoff(graph, isolated_locations)
        depot = handoff["location_order"].index("depot")
        isolated = handoff["location_order"].index("isolated_stop")
        self.assertTrue(math.isinf(handoff["cost_matrix"][depot][isolated]))


if __name__ == "__main__":
    unittest.main()

