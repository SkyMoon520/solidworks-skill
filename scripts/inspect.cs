// Read the active part without rebuilding or changing selections.
if(doc==null) throw new Exception("Activate the part to inspect");
var part=doc as PartDoc;
if(part==null) throw new Exception("Expected a part document");
var output=new System.Text.StringBuilder();
output.AppendLine(doc.GetTitle()+" | "+doc.GetPathName());
var bodies=part.GetBodies2(0,false) as object[] ?? new object[0];
output.AppendLine("Solid bodies (including hidden): "+bodies.Length);
foreach(Body2 body in bodies){
    var box=(double[])body.GetBodyBox();
    var props=(double[])body.GetMassProperties(1.0);
    output.AppendFormat(System.Globalization.CultureInfo.InvariantCulture,
        "{0}: {1} faces, approx XYZ {2:F3} x {3:F3} x {4:F3} mm, volume {5:F3} mm^3\n",
        body.Name, body.GetFaceCount(), (box[3]-box[0])*1000,
        (box[4]-box[1])*1000, (box[5]-box[2])*1000, props[3]*1e9);
}
int issues=0;
for(var f=(Feature)doc.FirstFeature(); f!=null; f=(Feature)f.GetNextFeature()){
    bool warning=false;
    int status=f.GetErrorCode2(out warning);
    if(status==0) continue;
    issues++;
    output.AppendLine(f.Name+" "+(warning?"warning ":"error ")+status);
}
return output.ToString()+"Top-level feature issues: "+issues+" | unsaved: "+doc.GetSaveFlag();
