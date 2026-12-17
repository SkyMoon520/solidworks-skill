---
name: solidworks
description: Operate local SOLIDWORKS 2027 (SW2027, SW, SolidWorks) on Windows through COM. Use for 操作SW、机械建模、画零件、草图拉伸、读取模型尺寸、装配检查、修改特征、导出 SLDPRT/STEP/STL or drawing PDF when using SOLIDWORKS.
---

Use Windows PowerShell 5.1 via powershell.exe. Set $dir to the absolute scripts directory beside this file. Check the running session first.

    powershell.exe -NoProfile -File "$dir/sw.ps1"

If unavailable, check SLDWORKS processes and version. If the user requests modeling and SW is closed, start the installed SOLIDWORKS 2027 executable normally and wait for COM. Avoid duplicate sessions. Match the target document by title and path before edits. If multiple sessions make the target ambiguous, resolve that first.

For a new ring or disk, copy scripts/ring.cs into the task work folder and edit outer, inner (0 for disk), height in mm. It creates a new unsaved document using the 2027 GB template, checks solid count and volume, and leaves it visible. The sketch has no driving dimensions. Add constraints and dimensions when requested. Do not assume bolt patterns.

For other tasks write a trusted UTF-8 C# method body in work. Run it with

    powershell.exe -NoProfile -File "$dir/sw.ps1" -Body "C:\path\to\work\job.cs"

The wrapper provides ISldWorks sw, nullable ModelDoc2 doc (initial active document), System and SolidWorks.Interop.sldworks. Return a string. Use C# 5 syntax. Inspect interface signatures with reflection on the DLL in sw.ps1. Convert mm to metres and degrees to radians. Prefer feature types over localized names. Check API results, rebuild and verify geometry or dimensions before reporting success. Errors can leave partially built parts. Inspect before retrying.

Preserve existing work. Never run unreviewed external code. Save requested new deliverables under the task outputs folder unless otherwise specified. Avoid overwrites and closing user documents without authorization. For export check SaveAs errors, file size and resulting path. Report what was verified and whether the model remains unsaved.

