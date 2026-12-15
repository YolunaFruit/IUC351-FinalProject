# IUC351 Final Project — Delivery Route Optimizer

## Project description

Our project is a delivery route optimizer for Bloomington, Indiana. A user will choose a starting location and several delivery stops. The program will find paths between the locations, estimate the travel time, and choose an efficient order for completing the deliveries.

The program can also respond when a road closes or traffic makes a road slower. We first tested the idea with a small example map. The December 3 version can now download real Bloomington road data from OpenStreetMap.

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

At the November 19 check-in, the road data was only an example and was not verified Bloomington street data.

### November 19–December 3

- Added a downloader for drivable Bloomington roads.
- Added five Bloomington depot and delivery locations.
- Matched each location to its nearest road node.
- Used our own A* code to calculate a route between every ordered pair.
- Produced the location order, directed travel-time matrix, and saved paths for Jerrod.
- Added one congestion example and one road-closure example.
- Produced both a normal handoff and a changed-conditions handoff.

## Next goals

### By December 3

- [x] Replace the example graph with Bloomington data from OpenStreetMap.
- [x] Recalculate paths after traffic or road closures change.
- [x] Produce normal and changed cost matrices for Jerrod.
- [ ] Connect Jerrod's Nearest Neighbor and 2-opt code after it is added to this repository.
- [ ] Produce one complete multi-stop delivery route after integration.

### By December 10

- Compare A* with Dijkstra's algorithm.
- Compare Nearest Neighbor with Nearest Neighbor plus 2-opt.
- Run test routes and record the results.
- Finish the report and demonstration.

## Files

- `demo.py`: runs the example
- `bloomington_demo.py`: downloads Bloomington roads and creates both real handoffs
- `route_optimizer/astar.py`: builds the graph and runs A*
- `route_optimizer/bloomington_data.py`: prepares OpenStreetMap roads and locations
- `route_optimizer/handoff.py`: creates Jerrod's cost matrix and JSON data
- `route_optimizer/sample_data.py`: contains the temporary example roads
- `tests/test_astar.py`: contains basic tests
- `data/README.md`: explains the shared data in simple terms
- `docs/DEC03_CHECKIN.md`: lists Joshua's December 3 work
- `jerrod_handoff_sample.json`: example data Jerrod can use

## Run the example

Python 3.10 or later is recommended.

```powershell
python demo.py
python -m unittest discover -s tests -v
```

## Run the Bloomington version

Python 3.10 or later is recommended.

```powershell
python -m pip install -r requirements.txt
python bloomington_demo.py
```

The first run downloads the Bloomington roads and saves them in the `data` folder. Later runs reuse the saved road data. OSMnx is used only to download and prepare OpenStreetMap data; our own A* implementation calculates the routes.

## Run the finished application computing the route sequence optimization
```
python optimizer.py
```

## Command line flag to compute costs using distance rather than time
```
python optimizer.py -d
```

Locations are taken as input in latitude, longitude pairs followed by pressing enter with an empty location to submit the list
Example:
```
Location 0: 39.34, -86.12
Location 1: 39.56, -86.94
Location 2: 
```
