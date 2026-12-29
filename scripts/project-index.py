"""Build a local HTML index without copying, moving or opening CAD documents."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
from html import escape
import os
from pathlib import Path

GROUPS = {
    "装配体": "sldasm",
    "零件": "sldprt",
    "工程图": "slddrw",
    "交换与加工": "step stp x_t x_b igs iges dxf dwg",
    "网格": "stl 3mf obj",
    "图纸与说明": "pdf txt md csv xls xlsx doc docx",
    "布局与展示": "png jpg jpeg gif webp mp4 avi mov",
    "归档": "zip 7z rar",
}
TYPES = {ext: group for group, exts in GROUPS.items() for ext in exts.split()}
SKIP = {".git", "__pycache__", "$recycle.bin"}
MODELS = {"sldprt", "sldasm"}
EXCHANGE = {"step", "stp"}


def linked(path):
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def fail(error):
    raise error


def scan(root):
    for folder, dirs, names in os.walk(root, onerror=fail):
        dirs[:] = [d for d in dirs if d.lower() not in SKIP
                   and not linked(Path(folder) / d)]
        for name in names:
            path = Path(folder) / name
            ext = path.suffix[1:].lower()
            if (ext in TYPES and not name.startswith(("~$", ".~", "._"))
                    and not linked(path) and path.is_file()):
                yield path, ext, path.stat()


def index(root, output):
    records = sorted(scan(root), key=lambda row: str(row[0]).casefold())
    if not records:
        raise ValueError("No recognized files in " + str(root))
    by_name = defaultdict(list)
    counts = Counter()
    for path, ext, stat in records:
        by_name[path.stem.casefold()].append((ext, stat.st_mtime))
        counts[TYPES[ext]] += 1
    page = ['<!doctype html><html lang="zh"><meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width,initial-scale=1">',
            '<title>机械项目索引</title><style>',
            'body{font:16px/1.6 system-ui;color:#163049;margin:4% auto;'
            'max-width:1100px;padding:0 4%}a{color:#076762}nav a{margin-right:1em}'
            'table{border-collapse:collapse;width:100%}td,th{text-align:left;'
            'padding:.55em;border-bottom:1px solid #dae3eb;overflow-wrap:anywhere}'
            'th{background:#edf4f6}small{color:#526576}</style>',
            '<h1>机械项目索引</h1>', f'<p>{escape(root.name)} · {len(records)} 个文件</p>',
            '<p>按文件名初筛。修改时间只能提示复核，无法验证几何、装配引用或版本。'
            '链接指向原件，目录移动后请重新生成。索引含本机路径，请留在本地。</p>',
            '<nav>']
    for i, group in enumerate(GROUPS):
        if counts[group]:
            page.append(f'<a href="#g{i}">{group} · {counts[group]}</a>')
    page.append('</nav>')
    for i, group in enumerate(GROUPS):
        if not counts[group]:
            continue
        page.append(f'<h2 id="g{i}">{group}</h2><table><tr><th>相对路径</th>'
                    '<th>修改时间</th><th>核对提示</th></tr>')
        for path, ext, stat in records:
            if TYPES[ext] != group:
                continue
            matches = by_name[path.stem.casefold()]
            models = [mtime for kind, mtime in matches if kind in MODELS]
            exchanges = [mtime for kind, mtime in matches if kind in EXCHANGE]
            note = ''
            if stat.st_size == 0:
                note = '空文件'
            elif ext in MODELS | EXCHANGE and (len(models) > 1 or len(exchanges) > 1):
                note = '多个同名候选，按配置或版次核对'
            elif ext in EXCHANGE and not models:
                note = '无同名模型，确认是否为装配参考'
            elif ext in MODELS and not exchanges:
                note = '无同名 STEP，按交付要求确认'
            elif ext in EXCHANGE and stat.st_mtime < models[0]:
                note = '早于同名模型，核对导出版次'
            elif ext == 'slddrw':
                note = '在 CAD 中检查视图引用'
            label = escape(path.relative_to(root).as_posix())
            ts = datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M')
            page.append(f'<tr><td><a href="{escape(path.as_uri())}">{label}</a></td>'
                        f'<td><small>{ts}</small></td><td>{note}</td></tr>')
        page.append('</table>')
    page.append('</html>')
    with output.open('x', encoding='utf-8') as stream:
        stream.write('\n'.join(page))
    return counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if not args.folder.is_dir() or args.output.suffix.lower() != '.html':
        parser.error('Supply a project directory and a new .html file')
    try:
        result = index(args.folder.resolve(), args.output)
        print(sum(result.values()), 'files indexed')
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
