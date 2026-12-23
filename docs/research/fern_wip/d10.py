import d9; from d9 import *
o9=dict(F['00b1b0e4'])
import d4; o4={}
import r1
SS=r1.SS; AA=r1.AA
F.clear()
a0='void asg(const char* s) { u32 m; char* q = dup(s, m); if (q) set(q, m); }'
A={}
for n,t in o9.items():
  if n[-1]=='0' and n[1] in '013': A[n]=t
SV2=['a = x; b = y;','b = y; a = x;','Qd q = y.q; Qd p = x.q; b.q = q; a.q = p;','Qd p = x.q; Qd q = y.q; b.q = q; a.q = p;','Vx q(y), p(x); b = q; a = p;','a.q = x.q; b.q = y.q;']
for i,b in enumerate(SV2):
  for s in ('const Vx& x, const Vx& y','Vx x, Vx y'):
    for ck in ('a','b'): A['S%d%s%s'%(i,s[0],ck)]=z2.replace(cur,'void set(%s) { %s }'%(s,b)).replace(TC['a'],TC[ck])
for n,t in A.items():
  assert a0 in t
  for j in (0,): A_('00b1b0e4',n+'_%d'%j,t.replace(a0,AA[j]))
if __name__=='__main__': main()
