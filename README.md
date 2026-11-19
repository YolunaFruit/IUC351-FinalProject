# IUC351 Final Project — Delivery Route Optimizer

## Project description

Our project is a delivery route optimizer for Bloomington, Indiana. A user will provide a starting location and several delivery stops. The program will:

1. find a road path between each pair of locations;
2. estimate the travel time for each path;
3. choose an efficient order for visiting the stops; and
4. recalculate the route when a road closes or traffic conditions change.

We are currently using a small example graph while we prepare real Bloomington road data. The main goal is to understand and implement the algorithms ourselves instead of using a library to solve the routing problem for us.

## Team

- **Joshua Park:** road data, A* pathfinding, and the travel-time matrix
- **Jerrod Kell:** delivery ordering with Nearest Neighbor and 2-opt
- **Both:** integration, testing, evaluation, and documentation

## Progress

### November 12

- Selected the Delivery Route Optimizer project.
- Divided the project into pathfinding and delivery-order sections.
- Decided to use Python and a directed, weighted road graph.
- Agreed that Joshua's section will give Jerrod a location list, cost matrix, and saved paths.
- Chose travel time as the main route cost.
- Planned to simulate road closures and traffic instead of relying on a live traffic service.

### November 12–19

- Created a small example road graph for testing.
- Added directed roads so travel from A to B can differ from B to A.
- Implemented an A* pathfinding prototype.
- Added travel-time and distance calculations.
- Added road closures and traffic multipliers.
- Generated travel costs between every delivery location.
- Created a JSON handoff file for Jerrod's optimization code.
- Added tests for normal routes, changed road conditions, directed costs, and unreachable locations.

The current data is only an example. It is not verified Bloomington street data.

## Next goals

### By December 3

- Replace the example graph with real Bloomington data from OpenStreetMap.
- Connect Jerrod's Nearest Neighbor and 2-opt code to the cost matrix.
- Recalculate paths after closures or congestion changes.
- Produce a complete multi-stop route.

### By December 10

- Compare A* with Dijkstra's algorithm.
- Compare Nearest Neighbor with Nearest Neighbor plus 2-opt.
- Run test scenarios and record results.
- Finish the README, report, and demonstration.

## Project files

- `demo.py`: runs the current example
- `route_optimizer/astar.py`: A* and road-graph code
- `route_optimizer/handoff.py`: creates the cost matrix and JSON handoff
- `route_optimizer/sample_data.py`: temporary example road data
- `tests/test_astar.py`: automated tests
- `data/README.md`: explanation of the data formats
- `jerrod_handoff_sample.json`: example output for the delivery-order code
- `docs/NOV19_CHECKIN.md`: November 19 progress notes

## Running the current prototype

Python 3.10 or later is recommended.

```powershell
python demo.py
python -m unittest discover -s tests -v
```

The current prototype uses only Python's standard library.

## AI assistance

AI tools may be used as assistants for planning, explanations, code suggestions, and debugging. The team is responsible for reviewing the work, understanding the algorithms, testing the code, and explaining the final project.
