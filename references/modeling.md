# Plate and lettering workflow

## Mounting patterns

1. Identify the actual sketch basis and the forward end. Record the existing outline, thickness, hole centers, radii and the function of each slot before removing features. Classify round holes from complete closed loops. Two semicircular ends on an obround are not two holes.
2. Keep a table of board envelopes, bolt centers, screw diameters and top/bottom mounting. Preserve referenced features when feasible. Check board edges against spacers and screw heads on the opposite face. A hole-center check alone cannot certify the assembly.
3. Convert mm to metres at the API boundary. A rectangular group centered at (x,y) uses x ± pitchX/2 and y ± pitchY/2. Check whether a board drawing is rotated relative to the part. Use the sketch transform rather than assuming global XY.
4. For a tracker, report both sensor-slot centerline to nominal axle and axle-to-axle distances. The physical probe, shaft and wheel envelopes require component data. Do not label a nominal clearance as tested.
5. Give groups distinct feature names. Recognize planes by type and verify orientation. Avoid localized feature names. Restore AddToDB and DisplayWhenAdded settings in finally blocks after batch sketch creation.

## Shallow engraving

- Work on a copy. Verify surface normal, local axes, legibility and material thickness. Respect the supplied artwork and keep decorative additions in a separate feature.
- Extract closed contours from the alpha channel or supplied vector paths. Keep the aspect ratio. Check for crossings, small gaps and missing counters after simplification. Raster-to-sketch conversion approximates edges. Do not claim pixel identity.
- Inspect the sketch with GetSketchContours and CheckFeatureUse(11, ref open, ref closed) for an extruded cut. Status 16 indicates double containment. For a star inside a letter O, cut the annular letter first and make the star a second shallow cut on the remaining island. Re-select the top face for each pass.
- In the demonstration, 0.10 mm cuts were made in a 2.50 mm plate. Use project-specific depths. Inspect the floor elevation and remaining thickness. Keep appearance separate from the physical engraving. Color can change on neutral export.
- If a new appearance temporarily colors the whole plate in preview, clear selections, switch to shaded view and rebuild before capturing the next frame.

## Verification

Run inspect.cs for a read-only baseline. GetBodyBox gives an approximate axis-aligned envelope. Include hidden bodies, check feature warnings and unsaved state, then verify critical dimensions independently using face/edge geometry. Rebuild edited documents and check the feature error codes before saving. On SaveAs, check return value, errors, warnings, non-empty files and the resulting document path. Reopen exported geometry or inspect planar STEP loops to compare hole counts, arc centers, slot extents and thickness. Preserve the original when validating a copy.
