# 3. Path Smoothing (10 points)

The original smoothing algorithm uses periodic PCHIP
interpolation, curvature evaluation, obstacle-clearance checks
and approximately 0.05 m waypoint resampling.

The selected smoothing knot spacing is 0.8 m.
The smoothed loop contains 753 waypoints over 37.616 m.

## Source code and data

- [PCHIP smoothing](../path_smoothing/track3_fbx_smoothing.py)
- [Baseline velocity profile](../path_smoothing/track3_velocity_profile.py)
- [Raw Dijkstra loop](../waypoints/Track3_FBX_Dijkstra_Full_Raw.csv)
- [Smoothed loop](../waypoints/Track3_FBX_Smoothed_Loop.csv)
- [Supplied optimized loop](../waypoints/Track3_FBX_Optimized_Loop.csv)
- [Baseline velocity profile data](../waypoints/Track3_FBX_Velocity_Profile.csv)
- [Final controller trajectory](../waypoints/Track3_FBX_Corrected_Velocity_Profile.csv)

![Smoothed trajectory](../figures/Track3_FBX_Smoothed_Preview.png)

The PCHIP script reads the full raw Dijkstra loop and writes
the smoothed loop. The velocity-profile script reads the
supplied `Track3_FBX_Optimized_Loop.csv` and writes the
baseline velocity profile; it does not consume the smoothed
CSV directly.

The final controller uses the 714-waypoint
`Track3_FBX_Corrected_Velocity_Profile.csv`. The utility that
created the intermediate optimized loop and the final
trajectory correction is not included, so those two CSV files
are retained as supplied project artifacts rather than
claimed as fully reproducible outputs.
