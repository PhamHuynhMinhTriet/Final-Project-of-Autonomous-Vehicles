# 2. Global Path Planning — Dijkstra

[Previous: Mapping](01-mapping.md) | [Project home](../README.md) | [Next: Smoothing](03-path-smoothing.md)

## Project Description

This section adapts the workflow of Tutorial 5 to the supplied Track 3 grid. The project runs an offline Python Dijkstra planner, not the ROS 2 planner node or planner-selection CLI in the instructor's base repository.

## Learning Objectives

- Convert world coordinates to occupancy-grid cells.
- Use a virtual wall and ordered checkpoints to avoid the inner shortcut.
- Apply a clearance-weighted cost and export a raw trajectory.

## Prerequisites

Complete [Mapping](01-mapping.md) and the [installation/data setup](06-runbook.md). Source the virtual environment.

# 1. Prepare the Map, Start and Goal

The [planner](../path_planning/track3_fbx_dijkstra_full.py) reads `maps/Track3_FBX_Planning_Loop.npz`, including the free mask, clearance, origin, resolution, virtual wall, start and goal.

World-to-grid conversion:

```python
def to_pixel(x, y):
    c = int(np.floor((x-ox)/res))
    r = h-1-int(np.floor((y-oy)/res))
    return r, c
```

## 1.1. Why a Virtual Wall?

Dijkstra normally seeks a minimum-cost route. A virtual wall in the planning grid prevents a direct shortcut near the start/goal. Nine intermediate checkpoints additionally guide the search around the outer circuit.

## 1.2. Choose the Checkpoints

The supplied coordinates are explicitly defined in the planner:

```python
checkpoints = [
    (2.50, 0.50), (3.35, -4.00), (3.10, -6.00),
    (0.00, -7.80), (-3.60, -6.40), (-3.60, -2.20),
    (-3.80, 3.60), (-2.40, 6.00), (1.50, 6.10),
]
```

These are world coordinates in meters. To select alternative points, use a world-coordinate map plot or RViz2 Publish Point with the fixed frame set to the aligned map frame. The original point-picking procedure is not recorded.

The code converts each checkpoint to a pixel and rejects points outside the map or outside the free mask.

# 2. Run Dijkstra

The algorithm uses an eight-connected grid, prohibits diagonal corner cutting and penalizes cells close to walls:

```text
cost = step * resolution * (1 + 3*(0.25/max(clearance, 0.05))^2)
```

It runs Dijkstra between consecutive targets, joins the segments and rejects a path that overlaps itself.

```bash
cd ~/autodrive_ws
source venv/bin/activate
PROJECT_ROOT="$HOME/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles"
python3 "$PROJECT_ROOT/path_planning/track3_fbx_dijkstra_full.py"
```

# 3. Export and Visualize the Raw Path

- Output: `~/autodrive_ws/waypoints/Track3_FBX_Dijkstra_Full_Raw.csv`
- Preview: `~/autodrive_ws/waypoints/Track3_FBX_Dijkstra_Full_Preview.png`
- Saved raw trajectory: [CSV](../waypoints/Track3_FBX_Dijkstra_Full_Raw.csv)

![Full Dijkstra route with checkpoints](../figures/Track3_FBX_Dijkstra_Full_Preview.png)

## Recorded Results

| Metric | Value |
|---|---:|
| Raw waypoints | 693 |
| Path length | 38.639 m |
| Intermediate checkpoints | 9 |

# 4. Common Problems

- **Checkpoint not safe:** inspect the inflated free mask and adjust its world coordinates.
- **No valid path:** check start, goal, virtual wall and connectivity.
- **Path overlaps itself:** revise checkpoint positions and order.
- **File not found:** copy the saved maps and waypoint data into the expected workspace directories using the runbook.

## Technical References

- [Tutorial 5 — Global Path Planning](https://github.com/VanegasMaykoll/AUTODRIVE/blob/main/Tutorial%205%3A%20Global%20Path%20Planning%20with%20the%20Base%20Repository.md)
- [Instructor's base repository](https://github.com/widegonz/Global_Planner)
