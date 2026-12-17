---
name: solidworks
description: Control SOLIDWORKS 2027 on Windows via COM. Use for SW2027 零件建模、底板孔位、草图拉伸、标志浅刻、录制建模过程、检查模型、导出 SLDPRT 或 STEP. Inspect a running session, verify a part, or record model-view frames for a demonstration.
---

# SOLIDWORKS 2027

Set $dir to this skill's absolute scripts directory. Use a new Windows PowerShell 5.1 process for each job. Check the session first.

    powershell.exe -NoProfile -File "$dir/sw.ps1"

If closed and modeling was requested, launch the installed SOLIDWORKS normally and wait for COM. Use a single session. The wrapper discovers the interop DLL beside the running executable. SW_INTEROP_DLL can point to the installed DLL. If selected=none appears with open documents, resolve the intended path instead of guessing.

## Inspect before changing

    powershell.exe -NoProfile -File "$dir/sw.ps1" -TargetPath "$part" -Body "$dir/inspect.cs"

Use an absolute path to an already open saved part. Without -TargetPath, doc is the initial active document and can be null. A targeted lookup does not activate a window. Before editing, verify the path again and ensure the target is active. Preserve originals and unsaved edits. Use a new file or copy unless overwriting is requested.

## Build and verify

For a ring or disk, copy scripts/ring.cs to the task work directory. Edit outer, inner (zero for a disk), and height in mm. Set SW_PART_TEMPLATE if the default GB template is absent. The example leaves an unsaved part with an undimensioned sketch. It checks body count and volume.

For custom jobs, write a trusted UTF-8 C# 5 method body and return a string. The wrapper exposes ISldWorks sw, ModelDoc2 doc and Capture(model). Inspect interop signatures when needed. Never execute an unreviewed body.

    powershell.exe -NoProfile -File "$dir/sw.ps1" -Body "$work/job.cs"

Read references/modeling.md for mounting patterns, shallow logo cuts, and export checks. For video, use references/recording.md and scripts/encode.py. Read Capture output from the modeling window only. Keep frames in work and deliverables in outputs unless directed otherwise.

Check rebuild status, feature errors, bodies, intended geometric dimensions, and exported files. Report what was verified, any missing assembly data, and unsaved state. If a job fails inspect the partial model before retrying. Do not close other documents or include private paths, design files, or footage in public examples without permission.
