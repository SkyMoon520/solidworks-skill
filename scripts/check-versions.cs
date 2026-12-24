// Run as a read-only body with sw.ps1 against a closed delivery folder.
string root = System.Environment.GetEnvironmentVariable("SW_PACKAGE_DIR");
if (String.IsNullOrWhiteSpace(root) || !Directory.Exists(root))
    throw new DirectoryNotFoundException("Set SW_PACKAGE_DIR to an existing extracted CAD folder.");

string requested = System.Environment.GetEnvironmentVariable("SW_EXPECTED_VERSION");
int expected = 0;
if (!String.IsNullOrWhiteSpace(requested) &&
    (!Int32.TryParse(requested, out expected) || expected <= 0))
    throw new ArgumentException("Use a positive file version code, e.g. 18000 for 2025.");

var openPaths = new System.Collections.Generic.HashSet<string>(StringComparer.OrdinalIgnoreCase);
foreach (ModelDoc2 model in sw.GetDocuments() as object[] ?? new object[0]) {
    string path = model.GetPathName();
    if (!String.IsNullOrEmpty(path)) openPaths.Add(Path.GetFullPath(path));
}

int checkedCount = 0, problems = 0;
var report = new System.Text.StringBuilder();
foreach (string file in Directory.EnumerateFiles(Path.GetFullPath(root), "*", SearchOption.AllDirectories)) {
    if (Path.GetFileName(file).StartsWith("~")) continue;
    string ext = Path.GetExtension(file).ToUpperInvariant();
    if (ext != ".SLDPRT" && ext != ".SLDASM" && ext != ".SLDDRW") continue;

    checkedCount++;
    try {
        if (openPaths.Contains(file)) throw new InvalidOperationException("Document is open");
        if (new FileInfo(file).Length == 0) throw new InvalidDataException("Empty file");
        string[] history = sw.VersionHistory(file) as string[];
        if (history == null || history.Length == 0) throw new InvalidDataException("No version history");
        string last = history[history.Length - 1];
        int version;
        if (String.IsNullOrEmpty(last) || !Int32.TryParse(last.Split('[')[0], out version) || version <= 0)
            throw new InvalidDataException("Unreadable last version record");
        if (expected != 0 && version != expected)
            throw new InvalidDataException("Expected " + expected + ", found " + version);
        report.AppendLine(version + "  " + file);
    } catch (Exception error) {
        problems++;
        report.AppendLine("ERROR  " + file + "  " + error.Message);
    }
}
if (checkedCount == 0) throw new InvalidDataException("No native SOLIDWORKS files found.");
report.AppendLine("Files checked: " + checkedCount + ", errors: " + problems);
if (problems > 0) throw new InvalidDataException(report.ToString());
return report.ToString();
