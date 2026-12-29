"""Screen circular clearance holes against fixed fastener axes, in millimetres."""
import argparse
import csv
import math
from pathlib import Path

FIELDS = ('layer', 'id', 'x', 'y', 'hole', 'axis_x', 'axis_y', 'shank', 'reserve')


def check(stream):
    rows = csv.DictReader(stream)
    if rows.fieldnames != list(FIELDS):
        raise ValueError('Expected columns ' + ','.join(FIELDS))
    seen, axes, results = set(), {}, []
    for row in rows:
        line = rows.line_num
        if None in row or not all(v and v.strip() for v in row.values()):
            raise ValueError(f'Row {line}: missing or extra fields')
        layer, key = row['layer'].strip(), row['id'].strip()
        if (layer, key) in seen:
            raise ValueError(f'Row {line}: duplicate layer and fastener')
        seen.add((layer, key))
        values = [float(row[k]) for k in FIELDS[2:]]
        x, y, hole, ax, ay, shank, reserve = values
        if (not all(map(math.isfinite, values)) or min(hole, shank) <= 0
                or reserve < 0):
            raise ValueError(f'Row {line}: invalid dimensions')
        if axes.setdefault(key, (ax, ay, shank)) != (ax, ay, shank):
            raise ValueError(f'Row {line}: inconsistent fixed axis or fastener')
        offset = math.hypot(x - ax, y - ay)
        margin = (hole - shank) / 2 - offset - reserve
        state = 'INTERFERENCE' if margin < -1e-9 else (
            'BOUNDARY' if margin <= 1e-9 else 'CLEAR')
        results.append((layer, key, offset, margin, state))
    if not results:
        raise ValueError('No holes supplied')
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    args = parser.parse_args()
    try:
        with args.csv.open(encoding='utf-8-sig', newline='') as source:
            results = check(source)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    for layer, key, offset, margin, state in results:
        print(f'{layer} / {key}  offset={offset:.5f}  margin={margin:.5f}  {state}')
    raise SystemExit(int(any(row[-1] != 'CLEAR' for row in results)))
