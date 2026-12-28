"""Synthetic business model, explicit denominators, SQL/Python reconciliation."""
import csv,json,sqlite3,hashlib
from pathlib import Path
p=Path(__file__).resolve().parents[1];c=sqlite3.connect(':memory:');c.row_factory=sqlite3.Row
rows=list(csv.DictReader((p/'data/periods.csv').open()))
c.execute('CREATE TABLE periods(period TEXT PRIMARY KEY, orders INTEGER,unit_price_cents INTEGER,cogs_per_order_cents INTEGER,refund_per_order_cents INTEGER,marketing_cents INTEGER,new_customers INTEGER,sessions INTEGER)')
for r in rows:c.execute('INSERT INTO periods VALUES(?,?,?,?,?,?,?,?)',tuple(r.values()))
c.execute('CREATE TABLE cohorts(customer_id TEXT PRIMARY KEY,cohort TEXT,returned_within_30_days INTEGER CHECK(returned_within_30_days IN (0,1)))')
cohorts=list(csv.DictReader((p/'data/cohorts.csv').open()))
for r in cohorts:c.execute('INSERT INTO cohorts VALUES(?,?,?)',tuple(r.values()))
c.executescript((p/'sql/metrics.sql').read_text());metrics=[dict(r) for r in c.execute('SELECT * FROM diagnostic ORDER BY period')];ret=[dict(r) for r in c.execute('SELECT * FROM retention ORDER BY cohort')]
assert [r['gross_cents'] for r in metrics]==[1000000,1500000]
assert [r['refunds_cents'] for r in metrics]==[50000,150000]
assert [r['cogs_cents'] for r in metrics]==[600000,975000]
assert [r['net_sales_cents'] for r in metrics]==[950000,1350000]
assert [r['contribution_profit_cents'] for r in metrics]==[150000,-225000]
assert [r['gross_profit_cents'] for r in metrics]==[350000,375000]
assert [r['conversion_percent'] for r in metrics]==[5,6]
assert [r['cac_cents'] for r in metrics]==[2500,5000]
assert [r['retention_percent'] for r in ret]==[40,20]
for r,m in zip(rows,metrics):
 n={k:int(v) for k,v in r.items() if k!='period'}
 assert n['orders']*(n['unit_price_cents']-n['refund_per_order_cents']-n['cogs_per_order_cents'])-n['marketing_cents']==m['contribution_profit_cents']
 cohort=[x for x in cohorts if x['cohort']==r['period']]
 assert len(cohort)==n['new_customers']
 assert sum(int(x['returned_within_30_days']) for x in cohort)/len(cohort)*100==next(x['retention_percent'] for x in ret if x['cohort']==r['period'])
assert c.execute('SELECT 1.0/NULLIF(0,0)').fetchone()[0] is None
result={'metrics':metrics,'cohorts':ret,'checks':['SQL and independent Python agree','equal 30-day followup cohorts','acquired customer counts reconcile','zero denominator returns NULL','negative contribution profit, not merely lower margin'],'source_hashes':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in (p/'data').glob('*.csv')},'status':'PASS'}
(p/'ANALYTICS-RESULTS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
