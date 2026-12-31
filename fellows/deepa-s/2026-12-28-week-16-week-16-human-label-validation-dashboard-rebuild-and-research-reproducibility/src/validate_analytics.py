from pathlib import Path
import json,csv,re
from fractions import Fraction
P=Path(__file__).resolve().parents[1]
EXAMPLES=[('Security clearance required.',False),('Maintain computer security systems.',True),('An active security clearance is required.',False),('Monitor security systems for failures.',True),('Prepare a project budget.',False),('Coordinate the weekly meeting.',False)]
def naive(t):return bool(re.search(r'\bsecurity\b',t,re.I))
def corrected(t):return naive(t) and not re.search(r'\bsecurity\s+clearance\b',t,re.I)
def precision(pred):
 tp=sum(bool(pred(t)) and y for t,y in EXAMPLES);fp=sum(bool(pred(t)) and not y for t,y in EXAMPLES);return {'true_positive':tp,'false_positive':fp,'precision':tp/(tp+fp)}
assert precision(naive)=={'true_positive':2,'false_positive':2,'precision':.5}
assert precision(corrected)=={'true_positive':2,'false_positive':0,'precision':1.0}
# Separate four-class synthetic illustration: NOT the six-phase research pilot.
M=[[20,5,0,0],[0,20,5,0],[5,0,20,0],[0,0,0,25]]
def kappa(matrix):
 k=len(matrix);assert k>1 and all(len(r)==k for r in matrix)
 assert all(isinstance(x,int) and x>=0 for row in matrix for x in row)
 n=sum(map(sum,matrix));assert n>0
 po=Fraction(sum(matrix[i][i] for i in range(k)),n)
 pe=sum(Fraction(sum(matrix[i]),n)*Fraction(sum(matrix[j][i] for j in range(k)),n) for i in range(k))
 if pe==1:return po,pe,None
 return po,pe,(po-pe)/(1-pe)
po,pe,kap=kappa(M);assert (po,pe,kap)==(Fraction(85,100),Fraction(1,4),Fraction(4,5))
assert kappa([[5,0],[0,5]])[2]==1
assert kappa([[5,0],[0,0]])[2] is None
for bad in [[],[[0,0],[0,0]],[[-1,2],[2,2]],[[1],[2]]]:
 try:kappa(bad)
 except AssertionError:pass
 else:raise AssertionError('Invalid input accepted')
research={'denominator_occupations_pr_reported':429,'affected_occupations':85,'affected_percent':85/429*100,'interpreter_before_reported_percent':18.5,'interpreter_after_percent':0}
f=P/'data/clearance-before-after.csv'
if f.exists():
 rows=list(csv.DictReader(f.open()));assert len(rows)==85;assert len({r['onet_soc'] for r in rows})==85
 r=next(r for r in rows if r['occupation']=='Interpreters and Translators');assert float(r['sustain_before'])==.1845 and float(r['sustain_after'])==0
 assert all(float(r['sustain_before'])!=float(r['sustain_after']) for r in rows)
 research['source_csv_interpreter_before']=.1845;research['source_csv_rows']=85
out={'synthetic_keyword_examples':[{'text':t,'reference_sustain':y,'naive':naive(t),'corrected':bool(corrected(t))} for t,y in EXAMPLES], 'naive':precision(naive),'corrected':precision(corrected),'synthetic_kappa':{'matrix':M,'observed':float(po),'expected':float(pe),'kappa':float(kap),'not_real_pilot':True},'reported_pilot':{'activities':100,'agreements':85,'disagreements':15,'kappa_approximate':.8,'adjudicated_matches_existing':75,'raw_reviewer_data_not_inspected':True},'research':research,'tests':'PASS'}
(P/'data/visualization.json').write_text(json.dumps(out,indent=2)+'\n');(P/'ANALYTICS-RESULTS.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS synthetic rules, precision, kappa, edge cases and available research CSV')
