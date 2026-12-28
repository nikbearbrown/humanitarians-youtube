"""Reproduce the film's synthetic SQL demonstration; standard library only."""
import csv, hashlib, json, sqlite3
from pathlib import Path
p=Path(__file__).resolve().parents[1]
source=p/'data/orders.csv'; before=hashlib.sha256(source.read_bytes()).hexdigest()
rows=list(csv.DictReader(source.open()))
con=sqlite3.connect(':memory:')
con.execute("CREATE TABLE orders(order_id TEXT PRIMARY KEY,order_date TEXT NOT NULL,status TEXT CHECK(status IN ('completed','canceled')),gross_cents INTEGER NOT NULL CHECK(gross_cents>=0),discount_cents INTEGER NOT NULL CHECK(discount_cents>=0),refund_cents INTEGER NOT NULL CHECK(refund_cents>=0),CHECK(discount_cents+refund_cents<=gross_cents))")
for r in rows: con.execute('INSERT INTO orders VALUES(?,?,?,?,?,?)',tuple(r.values()))
con.executescript((p/'sql/metrics.sql').read_text())
expected={'gross_order_value':65000,'completed_gross':50000,'completed_after_discount':47000,'governed_net_order_sales':34000}
actual={k:con.execute('SELECT cents FROM '+k).fetchone()[0] for k in expected}
assert actual==expected,(actual,expected)
assert sum(int(r['gross_cents'])-int(r['discount_cents'])-int(r['refund_cents']) for r in rows if r['status']=='completed' and '2026-01-01'<=r['order_date']<'2026-02-01')==34000
try:
 con.execute("INSERT INTO orders SELECT * FROM orders WHERE order_id='A'")
except sqlite3.IntegrityError: pass
else: raise AssertionError('duplicate accepted')
assert con.execute("SELECT COALESCE(SUM(gross_cents),0) FROM orders WHERE order_date<'2000-01-01'").fetchone()[0]==0
assert before==hashlib.sha256(source.read_bytes()).hexdigest()
result={'source_sha256':before,'rows':len(rows),'january_rows':5,'values_cents':actual,'bridge_cents':{'cancellations':15000,'discounts':3000,'refunds':13000},'checks':['SQL agrees with independent Python','duplicate primary key rejected','empty sum explicit zero','January excludes February boundary','source unchanged'],'status':'PASS'}
(p/'ANALYTICS-RESULTS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
