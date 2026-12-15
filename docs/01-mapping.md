# 1. Mapping (10 points)

The repository includes the Track 3 occupancy-map outputs:

- [Occupancy map](../maps/Track3_FBX_Map_candidate.pgm)
- [Map configuration](../maps/Track3_FBX_Map_candidate.yaml)
- [Planning grid](../maps/Track3_FBX_Planning_Grid.npz)
- [Loop planning grid](../maps/Track3_FBX_Planning_Loop.npz)

The map resolution is 0.05 m/pixel and the image dimensions are 237 x 382 pixels. The planning grid stores Euclidean distance-transform clearance and an inflation radius of 0.25 m.

[Planning-grid consistency checker](../mapping/verify_planning_grid.py) recomputes the clearance/free-cell arrays from the saved occupancy image and checks them against the stored grid.

**Missing source:** the original mapping/SLAM or FBX-to-occupancy-map generation script is not currently in this repository. The consistency checker verifies an existing map; it does not create the map. Add the original mapping launch/config/source if it is available.
