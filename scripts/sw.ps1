param([string]$Body)
$ErrorActionPreference='Stop'
$dll=$env:SW_INTEROP_DLL
if(!$dll){
  $apps=@(Get-Process SLDWORKS | Where-Object {$_.Path})
  if($apps.Count -ne 1){throw 'Open one SOLIDWORKS 2027 session or specify SW_INTEROP_DLL'}
  $dll=Join-Path (Split-Path $apps[0].Path) 'SolidWorks.Interop.sldworks.dll'
}
if(!$Body){$code='return sw.RevisionNumber()+" docs="+sw.GetDocumentCount()+" active="+(doc==null?"none":doc.GetTitle());'}
else{$code=Get-Content -LiteralPath $Body -Raw -Encoding UTF8}
Add-Type -Path $dll
Add-Type -ReferencedAssemblies $dll -TypeDefinition @"
using System;
using SolidWorks.Interop.sldworks;
public static class SwLink {
 public static string Run(){
 var sw=(ISldWorks)System.Runtime.InteropServices.Marshal.GetActiveObject("SldWorks.Application.35");
 if(!sw.RevisionNumber().StartsWith("35.")) throw new Exception("Expected SW 2027");
 var doc=(ModelDoc2)sw.ActiveDoc;
 $code
 }
}
"@
[SwLink]::Run()

