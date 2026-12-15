# 2. Global Path Planning (10 points)

The full Dijkstra planner searches an eight-connected occupancy grid using clearance-weighted movement costs:

```text
step * resolution * (1 + 3*(0.25/max(clearance,0.05))**2)
```

Diagonal corner cutting is prohibited. Nine intermediate checkpoints define the ordered route. The full raw path contains 693 waypoints and measures 38.639 m.

## Source and output

- [Dijkstra full planner](../path_planning/track3_fbx_dijkstra_full.py)
- [Planning loop grid](../maps/Track3_FBX_Planning_Loop.npz)
- [Raw trajectory](../waypoints/Track3_FBX_Dijkstra_Full_Raw.csv)

![Dijkstra route](../figures/Track3_FBX_Dijkstra_Full_Preview.png)

Run from the original workspace root `~/autodrive_ws`:

```bash
python3 path_planning/track3_fbx_dijkstra_full.py
```
