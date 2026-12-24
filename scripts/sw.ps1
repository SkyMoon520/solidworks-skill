param([string]$Body, [string]$FrameDir, [string]$TargetPath)
$ErrorActionPreference='Stop'
$dll=$env:SW_INTEROP_DLL
$apps=@(Get-Process SLDWORKS -ErrorAction SilentlyContinue | Where-Object {$_.Path})
if($apps.Count -ne 1){throw 'Open exactly one SOLIDWORKS 2027 session before running this command.'}
if(!$dll){$dll=Join-Path (Split-Path $apps[0].Path) 'SolidWorks.Interop.sldworks.dll'}
if(!(Test-Path -LiteralPath $dll -PathType Leaf)){throw 'Set SW_INTEROP_DLL to your installed SolidWorks.Interop.sldworks.dll.'}
if(!$Body){$code='return sw.RevisionNumber()+" docs="+sw.GetDocumentCount()+" selected="+(doc==null?"none":doc.GetTitle());'}
else{$code=Get-Content -LiteralPath $Body -Raw -Encoding UTF8}
if($TargetPath){$TargetPath=(Resolve-Path -LiteralPath $TargetPath).ProviderPath}
if($FrameDir){
  if(Test-Path -LiteralPath $FrameDir){throw 'Choose a new frame directory for each take.'}
  $FrameDir=(New-Item -ItemType Directory -Path $FrameDir).FullName
}
Add-Type -Path $dll
Add-Type -ReferencedAssemblies $dll -TypeDefinition @"
using System;
using System.IO;
using SolidWorks.Interop.sldworks;
public static class SwLink {
 static string folder;
 static int index;
 public static void Capture(ModelDoc2 model) {
   if(String.IsNullOrEmpty(folder)) throw new Exception("Specify -FrameDir for Capture");
   if(model==null) throw new Exception("No model to capture");
   var file=Path.Combine(folder,index.ToString("D6")+".bmp");
   model.GraphicsRedraw2();
   if(File.Exists(file) || !model.SaveBMP(file,1920,1080) || !File.Exists(file) || new FileInfo(file).Length<54)
     throw new Exception("Frame write failed: "+file);
   index++;
 }
 public static string Run(string frameDir, string target){
   SwLink.folder=frameDir;
   SwLink.index=0;
   var sw=(ISldWorks)System.Runtime.InteropServices.Marshal.GetActiveObject("SldWorks.Application.35");
   if(!sw.RevisionNumber().StartsWith("35.")) throw new Exception("Expected SW 2027");
   var doc=(ModelDoc2)sw.ActiveDoc;
   if(!String.IsNullOrEmpty(target)){
     doc=sw.GetOpenDocumentByName(target) as ModelDoc2;
     if(doc==null || !String.Equals(doc.GetPathName(),target,StringComparison.OrdinalIgnoreCase))
       throw new Exception("Requested file is not open: "+target);
   }
   $code
 }
}
"@
[SwLink]::Run($FrameDir,$TargetPath)
