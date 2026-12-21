import json, math 
from pathlib import Path 
from collections import Counter 

root=Path(__file__).resolve().parents[1]
rows=[]

for rd,line in enumerate((root/'analysis/scores-by-round.txt').read_text().splitlines(),1):
    scores=line.split(); assert len(scores)==9
    for i,s in enumerate(scores,1):
        h,a=map(int,s.split('-'))
        rows.append(dict(round=rd,match=i,home=h,away=a,fans=rd<=25 and (rd,i) not in [(21,9),(24,9)],split='test' if rd%3==0 else 'train'))

assert len(rows)==306 

# Fit on training only, no test outcomes in parameter estimates.
train=[r for r in rows if r['split']=='train']

def count(rs):
    return dict(n=len(rs),wins=sum(r['home']>r['away'] for r in rs),draws=sum(r['home']==r['away'] for r in rs),losses=sum(r['home']<r['away'] for r in rs))

def bygroup(rs): return [count([r for r in rs if r['fans']==f]) for f in [True,False]]

tr=bygroup(train); p=[g['wins']/g['n'] for g in tr]; pooled=sum(g['wins'] for g in tr)/len(train)

def score(groups,ps):return sum(g['wins']*math.log10(v)+(g['n']-g['wins'])*math.log10(1-v) for g,v in zip(groups,ps))

# Final evaluation with fixed parameters.
test=[r for r in rows if r['split']=='test']; te=bygroup(test); allg=bygroup(rows)

def gap(groups,ps):return sum(abs(g['wins']-g['n']*v) for g,v in zip(groups,ps))/sum(g['n'] for g in groups)

d=p[0]-p[1]; se=math.sqrt(sum(v*(1-v)/g['n'] for g,v in zip(tr,p)))

result=dict(train=tr,test=te,all=allg,p=p,pooled=pooled,trainScore=score(tr,p),testScore=score(te,p),baselineTestScore=score(te,[pooled]*2),gap=gap(te,p),baselineGap=gap(te,[pooled]*2),diff=d,ci=[d-1.96*se,d+1.96*se])

(root/'app/matches.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')

(root/'analysis/results.json').write_text(json.dumps(result,indent=2)+'\n')

print(json.dumps(result,indent=2))
