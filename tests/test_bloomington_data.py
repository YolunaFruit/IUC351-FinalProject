import unittest

from bloomington_demo import create_demo_conditions
from route_optimizer.bloomington_data import convert_osmnx_graph


class FakeRoadGraph:
    # Method Description:
    #   Creates a very small object that acts like the parts of an OSMnx graph
    #   used by convert_osmnx_graph().
    # Gets:
    #   Example road-node and road-edge data.
    # Inputs:
    #   None
    # Outputs:
    #   A fake graph used by the conversion test.
    def __init__(self):
        self.node_data = {
            10: {"y": 39.16, "x": -86.53},
            20: {"y": 39.17, "x": -86.52},
        }
        self.edge_data = [
            (
                10,
                20,
                0,
                {
                    "length": 100.0,
                    "speed_kph": 30.0,
                    "travel_time": 12.0,
                    "oneway": True,
                    "name": "Example Street",
                },
            )
        ]

    # Method Description:
    #   Returns node records in the same form used by an OSMnx graph.
    # Gets:
    #   The fake node data stored above.
    # Inputs:
    #   data
    # Outputs:
    #   A list of node ID and node-data pairs.
    def nodes(self, data=False):
        return list(self.node_data.items())

    # Method Description:
    #   Returns edge records in the same form used by an OSMnx graph.
    # Gets:
    #   The fake edge data stored above.
    # Inputs:
    #   keys, data
    # Outputs:
    #   A list of directed road-edge records.
    def edges(self, keys=False, data=False):
        return self.edge_data


class BloomingtonDataTests(unittest.TestCase):
    # Method Description:
    #   Checks that OSMnx-style data becomes the lists expected by our A* code.
    # Gets:
    #   A small fake road graph.
    # Inputs:
    #   self
    # Outputs:
    #   Passes when the converted node and edge values are correct.
    def test_convert_osmnx_graph(self):
        nodes, edges = convert_osmnx_graph(FakeRoadGraph())

        self.assertEqual(nodes[0]["node_id"], 10)
        self.assertEqual(edges[0]["from_node"], 10)
        self.assertEqual(edges[0]["to_node"], 20)
        self.assertEqual(edges[0]["base_time_s"], 12.0)

    # Method Description:
    #   Checks that the changed-conditions example contains traffic and a closure.
    # Gets:
    #   A successful A* path containing four directed road edges.
    # Inputs:
    #   self
    # Outputs:
    #   Passes when one road is slowed and one road is closed.
    def test_create_demo_conditions(self):
        path_result = {
            "path_edges": [[1, 2], [2, 3], [3, 4], [4, 5]],
        }

        conditions = create_demo_conditions(path_result)

        self.assertEqual(conditions[0]["traffic_multiplier"], 1.75)
        self.assertEqual(conditions[1]["status"], "closed")
        self.assertEqual(conditions[1]["from_node"], 3)


if __name__ == "__main__":
    unittest.main()
