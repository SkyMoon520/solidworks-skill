---
name: solidworks
description: Use for SOLIDWORKS on Windows via 2027 COM, including SW 零件建模、机械项目整理、文件归类、底板孔位、支架共孔与隔柱校核、草图拉伸、标志浅刻、装配体与配合、干涉检查、工程图、国标标题栏和明细栏、序号引线、截图、建模录制、STEP/DXF/PDF 导出、另存为 SW2025 及压缩包引用检查. Inspect and verify SLDPRT, SLDASM and SLDDRW files.
---

# SOLIDWORKS 2027

## Mechanical projects and mounting stacks

For project inventory, mixed hardware, two-sided mounting or common holes, read [mechanical-projects.md](references/mechanical-projects.md). Use scripts/project-index.py for a local-only HTML index and scripts/check-stack.py for fixed-axis clearance checks from measured CSV rows. These offline tasks do not require a running CAD session. Preserve references and identify the layers each fastener actually crosses.

## Live CAD session

Set $dir to this skill's absolute scripts directory. Use a new Windows PowerShell 5.1 process for each job. Check the session first.

    powershell.exe -NoProfile -File "$dir/sw.ps1"

If closed and the requested task needs COM, launch the installed SOLIDWORKS normally and wait for COM. Use a single session. The wrapper discovers the interop DLL beside the running executable. SW_INTEROP_DLL can point to the installed DLL. If selected=none appears with open documents, resolve the intended path instead of guessing.

## Inspect before changing

    powershell.exe -NoProfile -File "$dir/sw.ps1" -TargetPath "$part" -Body "$dir/inspect.cs"

Use an absolute path to an already open saved part. Without -TargetPath, doc is the initial active document and can be null. A targeted lookup does not activate a window. Before editing, verify the path again and ensure the target is active. Preserve originals and unsaved edits. Use a new file or copy unless overwriting is requested.

## Build and verify

For a ring or disk, copy scripts/ring.cs to the task work directory. Edit outer, inner (zero for a disk), and height in mm. Set SW_PART_TEMPLATE if the default GB template is absent. The example leaves an unsaved part with an undimensioned sketch. It checks body count and volume.

For custom jobs, write a trusted UTF-8 C# 5 method body and return a string. The wrapper exposes ISldWorks sw, ModelDoc2 doc and Capture(model). Inspect interop signatures when needed. Never execute an unreviewed body.

    powershell.exe -NoProfile -File "$dir/sw.ps1" -Body "$work/job.cs"

## Assemblies, drawings and delivery

For assemblies, drawings, screenshots, release conversion or package checks, read [references/delivery.md](references/delivery.md). Check item references, title blocks and exported sheets against the requested changes. Test archives from a fresh extraction. Use scripts/check-versions.cs for a read-only inventory or a strict target-version check.

Read references/modeling.md for mounting patterns, shallow logo cuts, and export checks. For video, use references/recording.md and scripts/encode.py. Read Capture output from the modeling window only. Keep frames in work and deliverables in outputs unless directed otherwise.

Check rebuild status, feature errors, bodies, intended geometric dimensions, and exported files. Report what was verified, any missing assembly data, and unsaved state. If a job fails inspect the partial model before retrying. Do not close other documents or include private paths, design files, or footage in public examples without permission.
