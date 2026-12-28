import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
for a,b,sy in (('00c728f8','00c734b0','_ZN10T_%sD0Ev'),('00c72cd8','00c737c8','_ZN10T_%sD1Ev')):
  s=rd('o3_'+b).replace(b,a); J=[]
  q=re.search(r'struct stub_Q_\w+ \{[^\n]*\};',s)[0]
  for d in ('if (p) { fn_00b2decc(p); p = 0; }','void*& e = p; if (e) { fn_00b2decc(e); e = 0; }','cl();'):
   for m in ('stub_Q_X q1, q2, q3;','stub_Q_X q[3];'):
    y=s.replace(q,('struct stub_Q_X { void* p; void cl() { if (p) { fn_00b2decc(p); p = 0; } } ~stub_Q_X() { %s } };'%d)).replace('stub_Q_%s q;'%a,m).replace('fn_00b2dfdc(p, 52)','fn_00b2dfdc(p, 112)').replace('stub_Q_','Q_').replace('_X','_'+a)
    # keep any earlier X_ struct names intact
    J.append((y,(d,m)))
  R=run(a,sy%a,J,['-O3']); keep(a,sy%a,'o3',R,J); print([(r[0],J[r[2]][1]) for r in R][:8])
a='00c98920'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
for d in ('(u16)((hkReferencedObject_X*)p)->m_memSizeAndFlags','*(u16*)&((hkReferencedObject_X*)p)->m_memSizeAndFlags'):
  J.append((x.replace('((hkReferencedObject_%s*)p)->m_memSizeAndFlags'%a,d.replace('X',a)),d))
J.append((x.replace('s16 m_memSizeAndFlags','u16 m_memSizeAndFlags'),'u16'))
sy='_ZN18hkSpuUtil_%sD0Ev'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:8])
