# 1. Mapping — Track 3 Occupancy Map

[Project home](../README.md) | [Next: Path planning](02-path-planning.md)

## Introduction

An occupancy map represents the environment as a two-dimensional grid. Global planning uses the free cells and distances to obstacles to search for a valid path.

Tutorial 3 describes online asynchronous mapping using SLAM Toolbox, LiDAR and TF. This project contains a supplied FBX-derived Track 3 map instead. The original map generation source is not included; the steps below verify and use the saved map rather than claim to recreate it with SLAM.

## Learning Objectives

- Read the map image and metadata.
- Understand the coordinate system and obstacle inflation.
- Verify the saved planning grid before running Dijkstra.

## Prerequisites

Install the offline Python dependencies and prepare the project using [Section 6](06-runbook.md).

# 1. Inspect the Map

| File | Purpose |
|---|---|
| [Track3_FBX_Map_candidate.pgm](../maps/Track3_FBX_Map_candidate.pgm) | Occupancy image |
| [Track3_FBX_Map_candidate.yaml](../maps/Track3_FBX_Map_candidate.yaml) | Map metadata |
| [Track3_FBX_Planning_Grid.npz](../maps/Track3_FBX_Planning_Grid.npz) | Clearance and inflated free-cell grid |
| [Track3_FBX_Planning_Loop.npz](../maps/Track3_FBX_Planning_Loop.npz) | Loop grid, including virtual wall and start/goal |

## 1.1. Map Parameters

```yaml
image: Track3_FBX_Map_candidate.pgm
mode: trinary
resolution: 0.05
origin: [-5.95, -9.35, 0.0]
negate: 0
occupied_thresh: 0.65
free_thresh: 0.25
```

The image is 237 × 382 pixels. Resolution is 0.05 m per cell; the origin locates the map in world coordinates.

# 2. Verify the Planning Grid

The [verification script](../mapping/verify_planning_grid.py) calculates Euclidean clearance from the saved occupancy image and classifies cells as free using the stored 0.25 m inflation radius.

```python
clearance = distance_transform_edt(image >= 254) * float(g["resolution"])
free = clearance >= float(g["inflation_radius"])
```

It checks the original free mask, clearance and the loop mask (`free & ~virtual_wall`).

Run:

```bash
cd ~/autodrive_ws
source venv/bin/activate
PROJECT_ROOT="$HOME/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles"
python3 "$PROJECT_ROOT/mapping/verify_planning_grid.py"
```

## 2.1. Recorded Result

[Grid reconstruction result](../results/grid_reconstruction_check.txt):

```text
Total cells: 90534
Safe cells: 36181
PLANNING GRID RECONSTRUCTION: PASS
```

This is a grid consistency check, not evidence of a collision-free drive.

# 3. Mapping with SLAM Toolbox — Tutorial Reference

If a new SLAM map is required, follow Tutorial 3: install `ros-humble-slam-toolbox`, verify the active LiDAR topic and TF chain, configure online asynchronous mapping, drive manually, then save the map image and metadata. The tutorial uses `slam_map -> map -> f1tenth_1 -> lidar`; confirm actual frames and clock settings on the local simulator before applying it.

This alternative workflow was not verified as the source of the supplied FBX map. Do not overwrite the existing Track 3 map with an unaligned SLAM map.

## Technical References

- [Tutorial 3 — SLAM Toolbox](https://github.com/nabihandres/AUTODRIVE/blob/main/Tutorial%203%3A%20Simultaneous%20Localization%20and%20Maping.md)
- [SLAM Toolbox for ROS 2 Humble](https://docs.ros.org/en/humble/p/slam_toolbox/)
