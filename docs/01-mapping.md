# 1. Mapping (10 points)

The archived occupancy map uses a resolution of 0.05 m/pixel
and dimensions of 237 x 382 pixels.

The planning grid uses Euclidean distance-transform clearance
and an inflation radius of 0.25 m.

## Files

- [Occupancy map](../maps/Track3_FBX_Map_candidate.pgm)
- [Map configuration](../maps/Track3_FBX_Map_candidate.yaml)
- [Planning grid](../maps/Track3_FBX_Planning_Grid.npz)
- [Loop grid](../maps/Track3_FBX_Planning_Loop.npz)
- [Planning-grid consistency check](../mapping/verify_planning_grid.py)
- [Verification results](../results/grid_reconstruction_check.txt)

The verification script recomputes the Euclidean distance
transform from the archived occupancy image and checks that
the resulting clearance and free-cell masks match the stored
planning-grid arrays exactly.

The original FBX-to-occupancy-image generator is not included.
This script verifies the archived map/grid processing; it does
not regenerate the map from the FBX model.
