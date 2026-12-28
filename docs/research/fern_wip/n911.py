import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n910 import *
from collections import defaultdict
def grp(R):
  d=defaultdict(list)
  for r in R: d[r[0]].append(r[2])
  for k in sorted(d)[:10]: print(k,len(d[k]),d[k][:6])
if __name__=='__main__':
  J=[(base(uf(T[a]),S3[b]),a+'/'+b) for a in T for b in S3 if a[2]!='d']
  J+=[(base(NN[b],RR[a]),a+'N'+b) for a in ('0','mp') for b in NN]
  J+=[(base(UU[b],RR[a]),a+'U'+b) for a in ('0','mp') for b in UU if a+b not in('mpf','mpg')]
  J+=[(base(CT[b],RR[a]),a+'C'+b) for a in ('0','mp') for b in CT]
  J+=[(base(SZ[b],RR[a]),a+'Z'+b) for a in ('0','mp') for b in SZ]
  J+=[(base(RT[b],RR[a]),a+'R'+b) for a in ('0','mp') for b in RT]
  grp(ev(J,top=0))
