"""Records, for each entry of the catalogue, the first commit of this repository in which the entry appears in a
result file (conjectures/REPORT.md, REPORT.md, README.md, paper/make_tables.py or paper/tables/catalogue.tex).
Run from the repository root after paper/make_tables.py has listed the entries:
    python3 paper/first_dates.py
Writes paper/tables/dates.tsv (entry, short commit hash, commit date and time in UTC). Needs the full history of the
branches main and conjectures (git fetch --unshallow)."""
import subprocess, re
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
FILES = ['conjectures/REPORT.md', 'REPORT.md', 'README.md', 'paper/make_tables.py', 'paper/tables/catalogue.tex']
ids = sorted(set(re.findall(r'\\oeis\{(A\d{6})\} &', open('paper/tables/catalogue.tex').read())))
def first(a):
    out = subprocess.run(['git', 'log', '--all', '-S', a, '--format=%h|%cI', '--date=iso-strict', '--'] + FILES,
                         capture_output=True, text=True, check=True).stdout.split()
    h, d = out[-1].split('|')
    d = datetime.fromisoformat(d).astimezone(timezone.utc).strftime('%Y-%m-%d %H:%M')
    return a, h[:7], d
with ThreadPoolExecutor(8) as ex:
    rows = list(ex.map(first, ids))
with open('paper/tables/dates.tsv', 'w') as f:
    for a, h, d in rows:
        f.write(f'{a}\t{h}\t{d}\n')
print(len(rows), 'entries;', 'dates from', min(r[2] for r in rows)[:10], 'to', max(r[2] for r in rows)[:10])
