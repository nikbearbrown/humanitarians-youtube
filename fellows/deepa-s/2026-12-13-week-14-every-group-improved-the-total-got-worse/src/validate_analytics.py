"""Synthetic Simpson reversal. Standard library only; run from any directory."""
from pathlib import Path
from fractions import Fraction
import json
DATA = [
    {"period": "Previous", "group": "Easy", "successes": 81, "cases": 90},
    {"period": "Previous", "group": "Hard", "successes": 1, "cases": 10},
    {"period": "Current", "group": "Easy", "successes": 19, "cases": 20},
    {"period": "Current", "group": "Hard", "successes": 16, "cases": 80},
]
def calculate(rows):
    if not rows: raise ValueError("No data")
    keys=set()
    for r in rows:
        key=(r['period'],r['group'])
        if key in keys: raise ValueError("Duplicate period/group")
        keys.add(key)
        if any(type(r[k]) is not int for k in ['successes','cases']): raise ValueError("Counts must be integers")
        if not 0 <= r['successes'] <= r['cases'] or r['cases'] <= 0: raise ValueError("Invalid counts")
    out=[]
    for period in dict.fromkeys(r['period'] for r in rows):
        rs=[r for r in rows if r['period']==period];n=sum(r['cases'] for r in rs);s=sum(r['successes'] for r in rs)
        terms=[Fraction(r['cases'],n)*Fraction(r['successes'],r['cases']) for r in rs]
        assert sum(terms)==Fraction(s,n)
        groups=[dict(r,rate=float(Fraction(r['successes'],r['cases'])),weight=float(Fraction(r['cases'],n))) for r in rs]
        out.append(dict(period=period,cases=n,successes=s,rate=float(Fraction(s,n)),groups=groups))
    return out

def test():
    o=calculate(DATA);a,b=o
    assert [g['rate'] for g in a['groups']]==[.9,.1]
    assert [g['rate'] for g in b['groups']]==[.95,.2]
    assert [g['weight'] for g in a['groups']]==[.9,.1]
    assert [g['weight'] for g in b['groups']]==[.2,.8]
    assert (a['successes'],b['successes'],a['rate'],b['rate'])==(82,35,.82,.35)
    assert all(y['rate']>x['rate'] for x,y in zip(a['groups'],b['groups']))
    assert b['rate']<a['rate']
    # Fixed-composition comparison: improvement does not reverse at common weights.
    assert sum(Fraction(r['cases'],100)*Fraction(s['successes'],s['cases']) for r,s in zip(DATA[:2],DATA[2:]))==Fraction(175,200)
    assert calculate([dict(period='x',group='x',successes=0,cases=1)])[0]['rate']==0
    assert calculate([dict(period='x',group='x',successes=1,cases=1)])[0]['rate']==1
    for bad in [[],[DATA[0],DATA[0]],[dict(DATA[0],cases=0)],[dict(DATA[0],successes=91)],[dict(DATA[0],successes=-1)],[dict(DATA[0],cases=90.5)]]:
        try: calculate(bad)
        except ValueError: pass
        else: raise AssertionError('Invalid input accepted')
    return o
if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];o=test()
    result={'synthetic':True,'periods':o,'tests':'PASS','causal_claim':False}
    (root/'data/visualization.json').write_text(json.dumps(result,indent=2)+'\n')
    (root/'ANALYTICS-RESULTS.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
