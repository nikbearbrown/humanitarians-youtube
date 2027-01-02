"""Counts the seven capture drivers and the functions they all share. capture_driver.gd is the script each game ran."""
import re
from pathlib import Path
games = sorted((Path(__file__).parent / 'games').glob('*/captures/capture_driver.gd'))
total, shared = 0, None
for f in games:
    t = f.read_text()
    n = len(t.splitlines())
    total += n
    names = {x for x in re.findall(r'^(?:static )?func (\w+)', t, flags=re.M) if not x.startswith('_')}
    shared = names if shared is None else shared & names
    print(f'{f.parent.parent.name[11:]}: {n:,} lines')
print(f'{len(games)} scripted players, {total:,} lines')
print(f'{len(shared)} shared functions')
print(', '.join(sorted(shared)))
