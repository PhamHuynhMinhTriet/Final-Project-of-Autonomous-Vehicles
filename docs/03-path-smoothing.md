# 3. Path Smoothing and Velocity Profile

[Previous: Path planning](02-path-planning.md) | [Project home](../README.md) | [Next: Control](04-control.md)

## Introduction

A raw grid path has discrete turns that can cause abrupt steering. Following the approach of Tutorial 5, the Track 3 path is smoothed using shape-preserving PCHIP interpolation and validated against the saved map.

## Learning Objectives

- Close and smooth the raw loop using arc-length interpolation.
- Check curvature and obstacle clearance.
- Assign waypoint speeds under lateral acceleration and braking constraints.

# 1. Smooth the Raw Trajectory

[track3_fbx_smoothing.py](../path_smoothing/track3_fbx_smoothing.py) reads the full raw Dijkstra path and the planning grid.

## 1.1. Close the Loop and Fit PCHIP

The first point is appended to the end, then x and y are interpolated against arc length using repeated samples for periodic treatment. Multiple knot spacings are evaluated. The selected spacing for the saved result is 0.8 m.

## 1.2. Validate the Curve

The script checks the smoothed curve against the original free mask (without the artificial wall), evaluates curvature, resamples at approximately 0.05 m and validates the final segments.

```bash
cd ~/autodrive_ws
source venv/bin/activate
PROJECT_ROOT="$HOME/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles"
python3 "$PROJECT_ROOT/path_smoothing/track3_fbx_smoothing.py"
```

![Raw and smoothed trajectory](../figures/Track3_FBX_Smoothed_Preview.png)

| Metric | Raw | Smoothed |
|---|---:|---:|
| Points | 693 | 753 |
| Length | 38.639 m | 37.616 m |

# 2. Generate the Baseline Velocity Profile

[track3_velocity_profile.py](../path_smoothing/track3_velocity_profile.py) reads the supplied optimized loop, not the smoothed CSV directly.

## 2.1. Geometry and Speed Limits

```python
V_MAX = 1.0
A_LAT = 0.50
A_ACCEL = 0.30
A_DECEL = 0.60
```

The script calculates signed curvature, steering feasibility and wall clearance. The curvature speed limit is based on the relationship between lateral acceleration and curvature:

```text
v_curve = sqrt(A_LAT / max(abs(curvature), 1e-6))
```

The minimum of the curvature, clearance and maximum-speed limits is used. Forward and backward passes enforce acceleration and braking constraints around the loop.

## 2.2. Run the Script

```bash
cd ~/autodrive_ws
source venv/bin/activate
PROJECT_ROOT="$HOME/autodrive_ws/src/Final-Project-of-Autonomous-Vehicles"
python3 "$PROJECT_ROOT/path_smoothing/track3_velocity_profile.py"
```

# 3. Waypoints and Final Trajectory

| File | Role |
|---|---|
| [Raw Dijkstra](../waypoints/Track3_FBX_Dijkstra_Full_Raw.csv) | Planner output |
| [Smoothed loop](../waypoints/Track3_FBX_Smoothed_Loop.csv) | PCHIP output |
| [Optimized loop](../waypoints/Track3_FBX_Optimized_Loop.csv) | Supplied input to velocity-profile script |
| [Baseline velocity profile](../waypoints/Track3_FBX_Velocity_Profile.csv) | Velocity-profile script output |
| [Corrected velocity profile](../waypoints/Track3_FBX_Corrected_Velocity_Profile.csv) | Final input to PID controller |

The intermediate optimization and final correction source are not included; those outputs are retained as supplied artifacts.

## 3.1. Final Path Statistics

[Recorded statistics](../results/path_statistics.json):

| Metric | Value |
|---|---:|
| Waypoints | 714 |
| Closed-loop length | 35.677 m |
| Median spacing | 0.04995 m |
| Minimum profile velocity | 0.465685 m/s |
| Maximum profile velocity | 1.0 m/s |
| Mean waypoint velocity | 0.869310 m/s |

These are planned values, not measured racing speeds. The runtime PID configuration further limits the target speed.

## Technical References

- [Tutorial 5 — Smoothing and Waypoints](https://github.com/VanegasMaykoll/AUTODRIVE/blob/main/Tutorial%205%3A%20Global%20Path%20Planning%20with%20the%20Base%20Repository.md)
- [SciPy PchipInterpolator](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.PchipInterpolator.html)
