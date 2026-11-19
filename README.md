# Joshua's November 19 A* Prototype

This folder completes Joshua's November 19 milestone from the proposal:

- a small standardized directed road graph;
- a from-scratch A* implementation;
- road closure and congestion support;
- directed pairwise cost-matrix generation;
- the path lookup and JSON handoff that Jerrod can consume; and
- automated tests using only Python's standard library.

The sample coordinates, place labels, roads, and travel times are a **test fixture**, not verified Bloomington road data. Replacing this fixture with OpenStreetMap data is the next milestone.

## Run it

Use Python 3.10 or later from this folder:

```powershell
python demo.py
python -m unittest discover -s tests -v
```

`demo.py` writes `jerrod_handoff_sample.json` beside the script.

## Joshua's input format

### `nodes`

Each node is a dictionary:

```python
{
    "node_id": "n0",
    "latitude": 39.1650,
    "longitude": -86.5350,
}
```

### `edges`

Each list item is one directed road edge:

```python
{
    "from_node": "n0",
    "to_node": "n1",
    "distance_m": 600.0,
    "speed_kph": 40.0,
    "base_time_s": 54.0,
    "one_way": False,
}
```

For an ordinary two-way road, the input should contain two directed edges. They may have different distances, speeds, or travel times. A one-way road contains only its permitted direction.

### `locations`

Locations map human-readable stops to graph nodes:

```python
{
    "location_id": "depot",
    "name": "Sample Delivery Depot",
    "node_id": "n0",
    "location_type": "depot",
}
```

### `conditions`

Conditions override a particular directed edge:

```python
{
    "from_node": "n1",
    "to_node": "n2",
    "status": "closed",
    "traffic_multiplier": 1.0,
}
```

An unspecified edge defaults to `open` with multiplier `1.0`. A congested edge stays open but uses a multiplier greater than `1.0`.

## A* output

`astar_search(graph, start_node, goal_node)` returns:

```python
{
    "status": "success",
    "path_nodes": ["n0", "n1", "n2", "n3"],
    "path_edges": [["n0", "n1"], ["n1", "n2"], ["n2", "n3"]],
    "travel_time_s": 206.571,
    "distance_m": 2000.0,
    "nodes_expanded": 3,
    "runtime_ms": 0.1,
}
```

For an unreachable destination, `status` is `unreachable`, the path lists are empty, and travel time and distance are `None`.

## Handoff to Jerrod

`build_handoff(...)` produces:

- `location_order`: defines the row and column meaning of the matrix;
- `cost_matrix`: directed pairwise travel costs;
- `path_lookup`: the full A* result for every ordered location pair;
- `cost_mode` and `cost_unit`: remove ambiguity about what the numbers mean.

Example matrix lookup:

```python
from_index = handoff["location_order"].index("depot")
to_index = handoff["location_order"].index("campus")
seconds = handoff["cost_matrix"][from_index][to_index]
path = handoff["path_lookup"]["depot->campus"]
```

The internal Python matrix uses `math.inf` for an unreachable pair. Strict JSON does not support infinity, so `write_handoff_json` converts that cell to `null`. Jerrod's code must treat `null` as unreachable rather than as a zero-cost trip.

## What to explain at the November 19 meeting

1. Roads are directed edges, so travel from A to B may differ from B to A.
2. A* ranks candidates with `f(n) = g(n) + h(n)`.
3. The time heuristic is straight-line distance divided by the fastest allowed graph speed.
4. Closures remove an edge from consideration; traffic multiplies its travel time.
5. Jerrod does not need the road graph to optimize delivery order. He receives a stable location order, cost matrix, and path lookup.
6. The sample data lets both people work independently until the real Bloomington data is ready.

## Next step for the December 3 milestone

Replace `sample_data.py` with an importer that creates the same four structures from real OpenStreetMap data. The A* and handoff modules should not need to change if the data contract remains stable.

