# Joshua — December 3 Check-in

## Completed for the pathfinding section

- Added a downloader for real drivable Bloomington roads from OpenStreetMap.
- Convert OSMnx road nodes and edges into the same lists used by our own A*.
- Added five Bloomington locations:
  - Downtown Bloomington depot
  - IU Sample Gates
  - Mother Bear's Pizza Campus
  - College Mall
  - IU Memorial Stadium
- Match each location to the nearest drivable road node.
- Run A* between every ordered pair of locations.
- Produce the directed travel-time matrix and path lookup for Jerrod.
- Save the normal handoff as JSON.
- Simulate congestion and a road closure on the depot-to-mall route.
- Recalculate every affected route and save a changed handoff JSON.
- Continue to report unreachable destinations as `null` costs.

## What Jerrod receives

The main files are:

```text
data/bloomington_handoff.json
data/bloomington_handoff_changed.json
```

Each contains:

- `location_order`
- `cost_matrix`
- `path_lookup`

Jerrod can run Nearest Neighbor and 2-opt on either cost matrix. The first file represents normal roads. The second represents the road closure and congestion example.

## Run the Bloomington example

```powershell
python -m pip install -r requirements.txt
python bloomington_demo.py
```

The first run downloads the roads and saves them. Later runs reuse the saved dataset.
