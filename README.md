# IUC351 Final Project — Delivery Route Optimizer

## Project description

Our project is a delivery route optimizer for Bloomington, Indiana. A user will choose a starting location and several delivery stops. The program will find paths between the locations, estimate the travel time, and choose an efficient order for completing the deliveries.

We also want the program to respond when a road closes or traffic makes a road slower. We are using a small example map first. Later, we will replace it with real Bloomington road data.

## Team

- **Joshua Park:** road data, A* pathfinding, and the travel-time matrix
- **Jerrod Kell:** delivery ordering with Nearest Neighbor and 2-opt
- **Both:** integration, testing, evaluation, and documentation

## Progress

### November 12

- Chose the Delivery Route Optimizer project.
- Split the project into pathfinding and delivery ordering.
- Decided to use Python and a directed road graph.
- Chose travel time as the main cost.
- Agreed that Joshua will give Jerrod a location list, cost matrix, and saved paths.

### November 12–19

- Created a small example road graph.
- Implemented an A* pathfinding prototype.
- Added roads that may have different costs in opposite directions.
- Added road closures and traffic multipliers.
- Generated travel times between the delivery locations.
- Created a sample JSON file for Jerrod.
- Added basic tests.

The current road data is only an example and is not verified Bloomington street data.

## Next goals

### By December 3

- Replace the example graph with Bloomington data from OpenStreetMap.
- Connect Jerrod's Nearest Neighbor and 2-opt code to the cost matrix.
- Recalculate paths after traffic or road closures change.
- Produce one complete multi-stop delivery route.

### By December 10

- Compare A* with Dijkstra's algorithm.
- Compare Nearest Neighbor with Nearest Neighbor plus 2-opt.
- Run test routes and record the results.
- Finish the report and demonstration.

## Files

- `demo.py`: runs the example
- `route_optimizer/astar.py`: builds the graph and runs A*
- `route_optimizer/handoff.py`: creates Jerrod's cost matrix and JSON data
- `route_optimizer/sample_data.py`: contains the temporary example roads
- `tests/test_astar.py`: contains basic tests
- `data/README.md`: explains the shared data in simple terms
- `jerrod_handoff_sample.json`: example data Jerrod can use

## Run the example

Python 3.10 or later is recommended.

```powershell
python demo.py
python -m unittest discover -s tests -v
```

The current prototype uses only Python's standard library.

