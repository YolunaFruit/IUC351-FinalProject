# Data Shared Between Joshua and Jerrod

This page explains the data without going through the A* code.

## What Joshua starts with

Joshua's road data is divided into four lists:

1. `NODES` contains road points and their coordinates.
2. `EDGES` contains roads connecting two nodes.
3. `LOCATIONS` contains the depot and delivery stops.
4. `CONDITIONS` contains temporary traffic or road closures.

The small example lists are in `route_optimizer/sample_data.py`. The real Bloomington lists are created by `route_optimizer/bloomington_data.py` and saved in `data/bloomington_dataset.json`.

## What Joshua gives Jerrod

Jerrod receives one dictionary containing three important parts.

### 1. Location order

```python
["depot", "campus", "mall", "restaurant"]
```

This tells Jerrod what each row and column in the matrix means.

### 2. Cost matrix

```python
[
    [0, 206.571, 306, 164.571],
    [224.571, 0, 224, 144],
    [352, 224, 0, 315],
    [174.857, 144, 315, 0],
]
```

The numbers are travel times in seconds. For example:

```text
matrix[0][1] = time from depot to campus
matrix[1][0] = time from campus to depot
```

Those two values can be different because roads are directed.

### 3. Path lookup

The path lookup saves the road path used for each pair:

```python
path = handoff["path_lookup"]["depot->campus"]
```

That result contains:

- the node order;
- the road edges;
- travel time;
- distance;
- number of nodes expanded; and
- runtime.

Jerrod does not need to change the road graph or A* code. His algorithms only need the location order and cost matrix. After he chooses the delivery order, the path lookup can recover the actual road path for each part of the trip.

## Missing paths

If a location cannot be reached, its matrix value is `null` in the JSON file. Jerrod's code should treat `null` as an impossible trip, not as a zero-cost trip.

## Sample file

The complete example is stored in `jerrod_handoff_sample.json`. Running `python demo.py` creates the file again.

## Real Bloomington files

Running `python bloomington_demo.py` creates these shared files:

- `bloomington_handoff.json`: routes and travel times under normal conditions;
- `bloomington_handoff_changed.json`: recalculated routes after congestion and a closure; and
- `bloomington_conditions.json`: the condition changes used in the second handoff.

Both handoff files use the same `location_order`, `cost_matrix`, and `path_lookup` structure as the sample file. Jerrod can give either cost matrix to Nearest Neighbor and 2-opt.
