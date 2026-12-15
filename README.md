# AutoDRIVE F1TENTH — Track 3 Autonomous Racing

## Project Description

This final project presents a complete autonomous racing workflow for a single F1TENTH vehicle in the AutoDRIVE simulator using ROS 2 Humble. A saved Track 3 map is used to plan an outer-circuit trajectory with Dijkstra, smooth it with PCHIP, assign waypoint velocities, and track the final closed trajectory using Pure Pursuit steering and feedforward speed control with PID correction.

![Track 3 global trajectory](figures/Track3_FBX_Dijkstra_Full_Preview.png)

## Learning Objectives

- Interpret an occupancy map and verify its planning grid.
- Plan a full outer lap using Dijkstra, a virtual wall and intermediate checkpoints.
- Smooth the trajectory and evaluate curvature, clearance and speed limits.
- Follow the final trajectory using ROS 2 pose feedback and autonomous control.
- Measure lap times and record ROS bag evidence.

## Prerequisites

- Ubuntu 22.04, ROS 2 Humble and Python 3.
- AutoDRIVE simulator and working `autodrive_f1tenth` bridge.
- Workspace at `~/autodrive_ws` with its Python virtual environment.
- Python dependencies listed in [requirements.txt](requirements.txt).

## Table of Contents

| Section | Tutorial | Assessment |
|---|---|---:|
| 1 | [Mapping and grid verification](docs/01-mapping.md) | 10 |
| 2 | [Global path planning — Dijkstra](docs/02-path-planning.md) | 10 |
| 3 | [Path smoothing and velocity profile](docs/03-path-smoothing.md) | 10 |
| 4 | [Autonomous control — Pure Pursuit + PID](docs/04-control.md) | 10 |
| 5 | [Recording and replaying ROS bags](docs/05-rosbag.md) | 10 |
| 6 | [Installation and step-by-step execution](docs/06-runbook.md) | — |

# 1. Project Workflow

```text
Saved Track 3 occupancy map (.pgm + .yaml)
    -> Planning grid (.npz) + virtual wall
    -> Dijkstra through nine checkpoints (693 raw points)
    -> PCHIP smoothing (753 points)
    -> Supplied optimized loop
    -> Velocity profile / supplied corrected trajectory (714 points)
    -> Pure Pursuit steering + feedforward/PID speed control
    -> Lap timing, video and ROS bag
```

The planning and smoothing scripts run offline. During racing, the controller reads the final corrected CSV and does not need the planner to run continuously.

# 2. Demonstration and Recorded Data

| Test | Goal | Controller configuration |
|---|---|---|
| Test 1 — Endurance | 10 laps without collision | `max_laps:=10` |
| Test 2 — Fastest lap | Measure and minimize lap time | `max_laps:=1` for single-lap timing |

- [Project demonstration video](https://youtu.be/O_Qx3UI3dBI)
- [ROS bag recordings — Google Drive](https://drive.google.com/drive/u/2/folders/1F7oqfcxfNYQXqNkDvdumoMUDKBw46IeZ)

The one-lap setting changes only the stopping condition; it is not a faster controller by itself. Use the actual video and recorded data to verify collision-free laps and measured times. No unverified lap times are reported here.

# 3. Repository Structure

```text
.
├── maps/                       # Occupancy map and planning grids
├── mapping/                    # Map/grid consistency checker
├── path_planning/              # Dijkstra global planner
├── path_smoothing/             # PCHIP and baseline velocity profile
├── waypoints/                  # Raw, smoothed, optimized and final CSVs
├── controller/
│   └── f1tenth_pid_controller/  # ROS 2 Python package
│       ├── f1tenth_pid_controller/ # Controller and optional TF broadcaster
│       ├── config/             # PID v5.2 YAML
│       └── launch/             # ROS 2 launch file
├── config/                     # RViz configuration
├── figures/                    # Route previews
├── results/                    # Map and trajectory statistics
├── docs/                       # Step-by-step tutorials
└── requirements.txt            # Offline Python dependencies
```

# 4. Results and Scope

| Artifact | Result |
|---|---|
| Occupancy grid | 237 × 382 cells, 0.05 m resolution |
| Grid check | [PASS](results/grid_reconstruction_check.txt) |
| Raw Dijkstra path | 693 points, 38.639 m |
| Smoothed path | 753 points, 37.616 m |
| Final closed loop | [714 points, 35.677 m](results/path_statistics.json) |

The saved FBX-derived map and planning assets were retained from the Track 3 reference project. The original FBX-to-map/SLAM generation source and the utilities producing the intermediate optimized loop and final correction are not included. The supplied PID v5.2 source uses pose feedback, not LiDAR collision avoidance. The packaged repository and single-lap mode have not been independently rebuilt and tested.

## Technical References

- [Tutorial 3 — Generating a 2D Map with SLAM Toolbox](https://github.com/nabihandres/AUTODRIVE/blob/main/Tutorial%203%3A%20Simultaneous%20Localization%20and%20Maping.md)
- [Tutorial 5 — Global Path Planning with the Base Repository](https://github.com/VanegasMaykoll/AUTODRIVE/blob/main/Tutorial%205%3A%20Global%20Path%20Planning%20with%20the%20Base%20Repository.md)
- [Instructor's Global Planner base repository](https://github.com/widegonz/Global_Planner)
- [Reference F1TENTH PID controller](https://github.com/shirleyesquibel53/f1tenth_pid_controller)
- [AutoDRIVE custom maps](https://github.com/shirleyesquibel53/autodrive-custom-maps)
- [Track 3 reference project — map and planning assets](https://github.com/thangtran07072004-blip/AutoDRIVE-Track3-Autonomous-Racing-Final-2026)
- [ROS 2 Humble documentation](https://docs.ros.org/en/humble/)
