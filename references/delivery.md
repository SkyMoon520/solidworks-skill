# Assembly and drawing delivery

## Check the inputs

- Inventory the source archive and the destination. Look for actual SLDPRT, SLDASM and SLDDRW files. STEP, DXF and a generator can serve as inputs. Inspect supplied code before execution. Keep an untouched source copy.
- Match the assembly components to the parts list by drawing number, name and quantity. Count component instances separately from unique files. Verify transforms, fixed components, mates and intended degrees of freedom. Check feature errors and rebuild. If running interference detection, record how coincident faces were handled and call Done() in a finally block.

## Review the drawing

- For GB drawings, check the applicable editions and course template. Useful starting points are GB/T 4458.2 (item references), GB/T 10609.1 (title blocks) and GB/T 10609.2 (item lists). Report the checks performed and any departures from the template.
- Check the sheet size, scale and projection method. Center the drawing name within its designated cell in the lower-right title block. Check the drawing number separately. Where the item list sits above the title block, align their edges and read the item rows from the bottom up.
- For a requested single column of balloons, give the centers one X coordinate. Use one Y coordinate for a row. Use even spacing where practical. Check leader tips against actual part boundaries, especially washers and thin walls. Keep leaders clear of each other, section labels and dimension text. Preserve controlled numbering. When renumbering is allowed, update every affected balloon and item row together and keep drawing identifiers stable.
- Use supplied technical requirements. If asked to remove them, check every affected sheet, including headings, numbered paragraphs and sheet-format notes. Preserve unrelated dimensions, fits and finish symbols.
- DXF import can add a blank sheet. Identify the populated sheet and confirm that any extra sheet is empty before removing it. Check GetSize in metres against the intended sheet size. Label static imported geometry and model-linked projections accurately. On a linked sheet, skip the sheet view returned by GetFirstView, iterate GetNextView and check ReferencedDocument.GetPathName() against the expected model for each view.
- Render the final PDF and inspect Chinese glyphs, diameter signs, hatching, arrowheads, leaders and title cells. Compare each single-page export with its corresponding page in the combined PDF. Check the native drawing separately. For UI screenshots, capture the intended SOLIDWORKS window with its tree and sheet tabs visible, clear selections and inspect the saved image. Capture(model) produces a viewport frame.

## Deliver a second release

1. Follow [the earlier-release checks](modeling.md#earlier-releases-and-drawing-checks). Work on a separate copy. If both releases may be open together, use distinct basenames where permitted. Map full source paths to copied paths before renaming. Detect collisions, including duplicate basenames in subfolders.
2. With copied parents closed, read direct references using `sw.GetDocumentDependencies2(parent, false, false, false)`. The returned array contains alternating names and paths. For each mapped path, call `sw.ReplaceReferencedDocument(parent, oldPath, copiedPath)` and re-read dependencies. Resolve unexpected external references before saving. Check both drawing-to-model and assembly-to-component links.
3. Check compatibility and inspect all advanced save destinations. In the tested 2027 to 2025 workflow, save each drawing, then assemblies from parents to children, then parts in the isolated set. Inspect success, errors and warnings after each save. Close only the working copies. Check every file with the script below.
4. Compare the archive manifest with the intended files and exclude temporary lock files. Extract into a fresh directory. Make staging copies unavailable during the test. If the staging directory is locked, relocate only the closed, verified working copies. Check the extracted versions and compare the files byte for byte.
5. Reopen the extracted assembly and each drawing. Check resolved paths against the extracted file map, including all referenced views on all sheets. Rebuild, check feature errors and repeat relevant interference checks. Close test copies without saving them in the newer client. State the file release and the client actually used to reopen it.

## Inspect versions without saving

From the skill root, with one SOLIDWORKS 2027 session, point the script at a closed, extracted package. Set the expected internal file version for a strict check. Omit it to inventory versions.

```powershell
$env:SW_PACKAGE_DIR = (Resolve-Path -LiteralPath '.\work\extracted').Path
$env:SW_EXPECTED_VERSION = '18000'  # SOLIDWORKS 2025
powershell.exe -NoProfile -File .\scripts\sw.ps1 -Body .\scripts\check-versions.cs
```

The script reads the last VersionHistory record for each native file recursively. Open files, unreadable records, an empty package or a version mismatch fail the check. Verify expected file counts and references separately.
