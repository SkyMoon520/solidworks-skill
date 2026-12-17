# SOLIDWORKS Skill for Codex

用自然语言操作 Windows 上的 SOLIDWORKS 2027。可以检查零件、绘制草图、生成实体，并把建模过程录成视频。

Control a local SOLIDWORKS 2027 session through COM. Inspect parts, build features, and record a modeling sequence as an MP4.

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

## 脚本 · Scripts

Run these commands from the repository root with one running session. The inspector reads the active part. Add `-TargetPath` with an open file’s absolute path to target it explicitly. The ring example creates an unsaved part with an undimensioned sketch and verifies volume.

```powershell
powershell.exe -NoProfile -File scripts/sw.ps1
powershell.exe -NoProfile -File scripts/sw.ps1 -Body scripts/inspect.cs
powershell.exe -NoProfile -File scripts/sw.ps1 -Body scripts/ring.cs
```

Set `SW_PART_TEMPLATE` to a blank .prtdot if the Chinese GB template is unavailable. Set `SW_INTEROP_DLL` to the installed SolidWorks.Interop.sldworks.dll to override detection. Review C# bodies before execution. They run with your local account permissions.

## 录制 · Recording

以下命令测试单帧截图。录制多帧时，在自己的建模脚本里按步骤调用 `Capture(model)`。每次录制使用新目录，避免覆盖已有帧。

```powershell
powershell.exe -NoProfile -File scripts/sw.ps1 -Body scripts/snapshot.cs -FrameDir work/take01
python scripts/encode.py work/take01 work/test.mp4 --fps 25
```

Encoding requires Python 3.9+ and FFmpeg with libx264. The encoder verifies the decoded frame count. [Recording guide](references/recording.md) · [Modeling and verification](references/modeling.md)

## License

Code and documentation are distributed under the [MIT License](LICENSE). The SKYMOON footage, preview and logo are shown for demonstration and are excluded from the software license. Independent project, unaffiliated with Dassault Systèmes.
