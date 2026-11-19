# Joshua — November 19 Check-in

## Completed

- Defined the shared list formats for nodes, directed edges, delivery locations, and changing road conditions.
- Created a small directed test graph with asymmetric travel costs and a one-way road.
- Implemented A* from scratch using a priority queue, best-known costs, parent pointers, and a geographic heuristic.
- Added support for travel-time and distance objectives.
- Added road closures and congestion multipliers.
- Generated the three handoff items Jerrod needs:
  - `location_order`
  - directed `cost_matrix`
  - `path_lookup`
- Added standard-library unit tests for the normal path, dynamic rerouting, matrix directionality, and unreachable destinations.

## Verified example

Normal depot-to-campus route:

```text
n0 -> n1 -> n2 -> n3
206.571 seconds
2,000 meters
```

After closing `n1 -> n2` and doubling the travel time of `n0 -> n2`:

```text
n0 -> n5 -> n3
308.571 seconds
2,800 meters
```

The sample directed travel-time matrix is:

| From / To | Depot | Campus | Mall | Restaurant |
|---|---:|---:|---:|---:|
| Depot | 0 | 206.571 | 306 | 164.571 |
| Campus | 224.571 | 0 | 224 | 144 |
| Mall | 352 | 224 | 0 | 315 |
| Restaurant | 174.857 | 144 | 315 | 0 |

The unequal values in opposite directions demonstrate why Jerrod must treat the matrix as directed.

## What Jerrod receives

`jerrod_handoff_sample.json` contains:

1. the fixed location ordering used by matrix indices;
2. the pairwise travel-time matrix in seconds; and
3. the complete node path and measurements for every ordered pair.

Jerrod can develop Nearest Neighbor and 2-opt without reading or modifying the road graph. He only needs this handoff structure.

## What to say during the meeting

> I created the small standardized graph and implemented the A* component. The graph uses directed edges, so A-to-B and B-to-A can have different costs. A* returns the node path, directed edges, travel time, distance, expanded-node count, and runtime. I also generate a directed cost matrix and path lookup for Jerrod. I tested a normal route and a changed-condition route where a closure and traffic multiplier force A* to choose a different path. The next step is replacing the sample graph with real Bloomington data without changing the handoff format.

## Environment note

The source is written for Python 3.10 or later and uses no third-party packages. This computer currently exposes only the Windows Store Python shortcut, not an installed Python interpreter. The route calculations and expected handoff were independently checked with the available runtime, but Python must be installed or selected in the development environment before running `demo.py` and the unit-test command.

