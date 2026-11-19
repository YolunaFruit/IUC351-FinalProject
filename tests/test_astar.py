import unittest

from route_optimizer import astar_search, build_graph, build_handoff
from route_optimizer.sample_data import (
    DYNAMIC_CONDITIONS,
    EDGES,
    LOCATIONS,
    NODES,
    NORMAL_CONDITIONS,
)


class AStarTests(unittest.TestCase):
    def setUp(self):
        self.graph = build_graph(NODES, EDGES, NORMAL_CONDITIONS)

    def test_normal_route(self):
        result = astar_search(self.graph, "n0", "n3")

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["path_nodes"], ["n0", "n1", "n2", "n3"])
        self.assertAlmostEqual(result["travel_time_s"], 206.571, places=3)

    def test_road_changes_create_a_different_route(self):
        changed_graph = build_graph(NODES, EDGES, DYNAMIC_CONDITIONS)
        result = astar_search(changed_graph, "n0", "n3")

        self.assertEqual(result["path_nodes"], ["n0", "n5", "n3"])
        self.assertAlmostEqual(result["travel_time_s"], 308.571, places=3)

    def test_cost_matrix_is_directed(self):
        handoff = build_handoff(self.graph, LOCATIONS)
        matrix = handoff["cost_matrix"]

        # Depot -> Campus and Campus -> Depot have different costs.
        self.assertNotEqual(matrix[0][1], matrix[1][0])
        self.assertEqual(matrix[0][0], 0.0)

    def test_unreachable_location(self):
        extra_nodes = NODES + [
            {"node_id": "isolated", "latitude": 39.18, "longitude": -86.54}
        ]
        graph = build_graph(extra_nodes, EDGES)
        result = astar_search(graph, "n0", "isolated")

        self.assertEqual(result["status"], "unreachable")
        self.assertIsNone(result["travel_time_s"])


if __name__ == "__main__":
    unittest.main()

