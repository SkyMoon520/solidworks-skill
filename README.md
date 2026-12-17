# SOLIDWORKS Skill for Codex

通过 Windows COM 连接正在运行的 SOLIDWORKS 2027，查询活动文档，或生成圆环和圆盘。示例会检查实体数量与体积，保留未保存的新零件。草图没有驱动尺寸。

A local Codex skill for SOLIDWORKS 2027. Inspect the active session or create a ring or disk with volume verification. No CAD binaries are included.

## 安装 / Installation

Windows PowerShell 5.1, Codex and a licensed SOLIDWORKS 2027 installation are required. Clone into your skills directory and start a new Codex conversation.

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { "$HOME\.codex" }
git clone https://github.com/SkyMoon520/solidworks-skill.git "$root\skills\solidworks"
Set-Location "$root\skills\solidworks"
```

打开一个 SW 2027 实例，向 Codex 输入「使用 $solidworks 创建外径 100、内径 50、厚 10 mm 的圆环」。也可在仓库目录直接运行以下命令。

## Quick test

Open one SOLIDWORKS 2027 session. The first command reads status. The second creates a new unsaved part (100 mm OD, 50 mm ID, 10 mm thick).

```powershell
powershell.exe -NoProfile -File scripts/sw.ps1
powershell.exe -NoProfile -File scripts/sw.ps1 -Body scripts/ring.cs
```

Set SW_PART_TEMPLATE to the absolute path of a blank .prtdot if the default Chinese GB template is unavailable. Set SW_INTEROP_DLL to the installed SolidWorks.Interop.sldworks.dll to override detection. Edit a copy of ring.cs to change dimensions in mm. Set inner to zero for a disk.

**安全提示 / Security** — 仅运行已审阅的代码。The wrapper compiles and executes C# with your user privileges. Review every body before running it. Back up your work before modifying existing documents.

## License

MIT. Independent project, unaffiliated with Dassault Systèmes.
