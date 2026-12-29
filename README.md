# SOLIDWORKS Skill for Codex

用自然语言操作 Windows 上的 SOLIDWORKS 2027。可建模、检查装配体、修订工程图、录制建模过程，并核验降版后的文件。

Control a local SOLIDWORKS 2027 session through COM. Build parts, inspect assemblies, review drawings, record modeling and check saved file versions.

## 实例展示 · SKYMOON

[![循迹小车底板上的月牙、连笔字标与双星瞳逐步成形](media/demo.gif)](https://github.com/SkyMoon520/solidworks-skill/raw/refs/heads/main/media/SKYMOON.mp4)

**[观看或下载 1080p 原片 · 28.24 秒](https://github.com/SkyMoon520/solidworks-skill/raw/refs/heads/main/media/SKYMOON.mp4)** · [仓库内视频文件](media/SKYMOON.mp4)

镜头从循迹小车底板移到车尾。蓝色线条按原图轮廓勾出月牙、字母和星瞳，随后分组浅刻 0.10 mm。两个 O 里的星瞳单独切除，避免草图出现多层嵌套。最后恢复深蓝底板和香槟金字标。

The preview is accelerated. The full demo uses 706 SOLIDWORKS model-view frames at 25 fps. The original CAD model and logo source are private. The recording helper captures frames from your own jobs.

## 安装 · Installation

需要 Windows PowerShell 5.1、Codex 和已授权的 SOLIDWORKS 2027。首次安装后开启新对话。Windows PowerShell 5.1 and a licensed SOLIDWORKS 2027 installation are required.

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { "$HOME\.codex" }
git clone https://github.com/SkyMoon520/solidworks-skill.git "$root\skills\solidworks"
Set-Location "$root\skills\solidworks"
```

打开一个 SW 2027 实例，在 Codex 里试试以下指令。

- 「用 $solidworks 检查当前零件的尺寸、实体数量和特征错误，先不改模型。」
- 「新建外径 100、内径 50、厚 10 mm 的圆环，校验体积。」
- 「在底板副本上浅刻我提供的标志，记录轮廓成形过程，输出 MP4。」

## 机械项目整理与共孔检查 · Offline tools

整理已有工程时，可以生成按类别浏览的本地索引。原文件留在原处，装配体和图纸的引用路径保持不变。索引含本机路径，请勿公开。使用 Python 3.12 或更高版本即可独立运行。

```powershell
python scripts/project-index.py "项目目录" "项目索引.html"
python scripts/check-stack.py "holes.csv"
```

遇到「上层螺钉换小了，底板要改孔吗？」这类问题，先查每颗螺钉穿过哪些层，再把各层孔位换算到同一坐标系。[多层板核对指南与 CSV 示例](references/mechanical-projects.md)说明了怎么检查偏心、径向余量、隔柱高度和螺纹终点。

The offline tools build a local file index and screen circular through-holes against fixed axes supplied in a CSV. They do not resolve CAD dependencies or certify physical fit.

## 脚本 · Scripts

Run these commands from the repository root with one running session. The inspector reads the active part. Add `-TargetPath` with an open file’s absolute path to target it explicitly. The ring example creates an unsaved part with an undimensioned sketch and verifies volume.

```powershell
powershell.exe -NoProfile -File scripts/sw.ps1
powershell.exe -NoProfile -File scripts/sw.ps1 -Body scripts/inspect.cs
powershell.exe -NoProfile -File scripts/sw.ps1 -Body scripts/ring.cs
```

Set `SW_PART_TEMPLATE` to a blank .prtdot if the Chinese GB template is unavailable. Set `SW_INTEROP_DLL` to the installed SolidWorks.Interop.sldworks.dll to override detection. Review C# bodies before execution. They run with your local account permissions.

## 工程图与降版 · Drawings and earlier releases

- 「检查标题栏、明细栏和引线，把序号排成一列，复核每个序号对应的零件。」
- 「另存一套 SW2025 文件，解压检查装配和工程图引用，说明用哪个版本回读。」

[交付检查指南](references/delivery.md)覆盖图纸排版、双版本引用和解压回读。[版本检查脚本](scripts/check-versions.cs)逐件读取已关闭文件的保存版本，支持指定目标版本。降版和重建由 SOLIDWORKS 完成。

## 录制 · Recording

以下命令测试单帧截图。录制多帧时，在自己的建模脚本里按步骤调用 `Capture(model)`。每次录制使用新目录，避免覆盖已有帧。

```powershell
powershell.exe -NoProfile -File scripts/sw.ps1 -Body scripts/snapshot.cs -FrameDir work/take01
python scripts/encode.py work/take01 work/test.mp4 --fps 25
```

Encoding requires Python 3.9+ and FFmpeg with libx264. The encoder verifies the decoded frame count. [Recording guide](references/recording.md) · [Modeling and verification](references/modeling.md)

## License

Code and documentation are distributed under the [MIT License](LICENSE). The SKYMOON footage, preview and logo are shown for demonstration and are excluded from the software license. Independent project, unaffiliated with Dassault Systèmes.
