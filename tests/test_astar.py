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
    # Method Description:
    #   Builds a normal graph before each test runs.
    # Gets:
    #   The example node, edge, and condition lists.
    # Inputs:
    #   self
    # Outputs:
    #   Stores the prepared graph in self.graph.
    def setUp(self):
        self.graph = build_graph(NODES, EDGES, NORMAL_CONDITIONS)

    # Method Description:
    #   Checks that A* finds the expected normal route.
    # Gets:
    #   The prepared example graph.
    # Inputs:
    #   self
    # Outputs:
    #   Passes when the path and travel time match the expected result.
    def test_normal_route(self):
        result = astar_search(self.graph, "n0", "n3")

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["path_nodes"], ["n0", "n1", "n2", "n3"])
        self.assertAlmostEqual(result["travel_time_s"], 206.571, places=3)

    # Method Description:
    #   Checks that closures and traffic cause A* to choose another route.
    # Gets:
    #   The example graph and dynamic road conditions.
    # Inputs:
    #   self
    # Outputs:
    #   Passes when the changed route matches the expected result.
    def test_road_changes_create_a_different_route(self):
        changed_graph = build_graph(NODES, EDGES, DYNAMIC_CONDITIONS)
        result = astar_search(changed_graph, "n0", "n3")

        self.assertEqual(result["path_nodes"], ["n0", "n5", "n3"])
        self.assertAlmostEqual(result["travel_time_s"], 308.571, places=3)

    # Method Description:
    #   Checks that opposite travel directions can have different costs.
    # Gets:
    #   The directed cost matrix produced by build_handoff().
    # Inputs:
    #   self
    # Outputs:
    #   Passes when the matrix is directional and has zero diagonal cost.
    def test_cost_matrix_is_directed(self):
        handoff = build_handoff(self.graph, LOCATIONS)
        matrix = handoff["cost_matrix"]

        # Depot -> Campus and Campus -> Depot have different costs.
        self.assertNotEqual(matrix[0][1], matrix[1][0])
        self.assertEqual(matrix[0][0], 0.0)

    # Method Description:
    #   Checks the result returned for a location with no connecting roads.
    # Gets:
    #   A graph containing one isolated node.
    # Inputs:
    #   self
    # Outputs:
    #   Passes when A* reports that the destination is unreachable.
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

