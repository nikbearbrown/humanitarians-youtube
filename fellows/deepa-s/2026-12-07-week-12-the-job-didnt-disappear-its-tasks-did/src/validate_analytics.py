from pathlib import Path
import json, math
P=Path(__file__).resolve().parents[1]
def task_index(rows):
 if not rows: raise ValueError('No tasks')
 if len({r['id'] for r in rows})!=len(rows): raise ValueError('Duplicate task')
 for r in rows:
  if r['score'] is None or not 0<=r['score']<=100 or r['weight']<0: raise ValueError('Invalid score or weight')
 denominator=sum(r['weight'] for r in rows)
 if denominator<=0: raise ValueError('Zero weight denominator')
 return {'equal':sum(r['score'] for r in rows)/len(rows),'weighted':sum(r['score']*r['weight'] for r in rows)/denominator,'weight_sum':denominator}
def missing_metrics(rows):
 if len({r['id'] for r in rows})!=len(rows): raise ValueError('Duplicate observation')
 for r in rows:
  if r['observed']!=(r['value'] is not None):raise ValueError('Indicator mismatch')
  if r['observed'] and not 0<=r['value']<=100:raise ValueError('Score out of range')
 values=[r['value'] for r in rows if r['observed']];n=len(rows);k=len(values);total=sum(values)
 return {'expected':n,'observed':k,'coverage':k/n if n else None,'available_mean':total/k if k else None,'zero_filled_mean':total/n if n else None,'lower_bound':total/n if n else None,'upper_bound':(total+100*(n-k))/n if n else None}
if __name__=='__main__':
 d=json.loads((P/'data/demo.json').read_text())
 if 'tasks' in d:
  result=task_index(d['tasks']);assert result=={'equal':42.5,'weighted':30.0,'weight_sum':10}
  for invalid in [[],[{'id':'a','score':None,'weight':1}],[{'id':'a','score':50,'weight':-1}],[{'id':'a','score':50,'weight':0}]]:
   try:task_index(invalid)
   except ValueError:pass
   else:raise AssertionError('Invalid input accepted')
 else:
  result=missing_metrics(d['records']);assert result['coverage']==.6 and math.isclose(result['available_mean'],100/3);assert result['zero_filled_mean']==20 and result['upper_bound']==60
  assert missing_metrics([])['available_mean'] is None
  assert missing_metrics([{'id':'x','observed':False,'value':None}])['available_mean'] is None
  assert missing_metrics([{'id':'x','observed':True,'value':0}])['available_mean']==0
  try:missing_metrics([{'id':'x','observed':False,'value':0}])
  except ValueError:pass
  else:raise AssertionError('Missing converted to zero')
 (P/'ANALYTICS-RESULTS.json').write_text(json.dumps({'synthetic':True,'results':result,'validation':'PASS','executed':'2026-12-07'},indent=2)+'\n');print(result)
