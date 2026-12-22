from pathlib import Path
import csv
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
with (root/'data/orders.csv').open(encoding='utf-8') as f:
    records = list(csv.DictReader(f))
assert len(records)==len(set(r['id'] for r in records))==5
assert sum(int(r['amount']) for r in records if r['status']=='paid') == 280
for path in sorted((root/'Lectures').glob('*/practice.py')):
    print(path.parent.name, flush=True)
    subprocess.run([sys.executable,str(path)],check=True)
for path in sorted((root/'Lectures').glob('*/trace.py')) + sorted((root/'Solutions').glob('*.py')) + [root/'Mini-Projects/reconcile.py']:
    print(path.name, flush=True)
    subprocess.run([sys.executable,str(path)],check=True)
print('Local checks passed.')
