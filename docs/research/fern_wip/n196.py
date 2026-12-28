import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
for a,b,sy in (('00c728f8','00c734b0','_ZN10T_%sD0Ev'),('00c72cd8','00c737c8','_ZN10T_%sD1Ev')):
  s=rd('o3_'+b).replace(b,a); J=[]
  q=re.search(r'struct stub_Q_\w+ \{[^\n]*\};',s)[0]
  I='static inline void rl_X(void*& e) { if (e) { fn_00b2decc(e); e = 0; } } static inline void rp_X(void** e) { if (*e) { fn_00b2decc(*e); *e = 0; } } '
  for qd,m in (('struct Q_X { void* p; ~Q_X() { rl_X(p); } };','Q_X q1, q2, q3;'),('struct Q_X { void* p; ~Q_X() { rp_X(&p); } };','Q_X q1, q2, q3;'),('struct Q_X { void *a, *b, *c; ~Q_X() { rl_X(c); rl_X(b); rl_X(a); } };','Q_X q;'),('struct Q_X { void *a, *b, *c; ~Q_X() { rp_X(&c); rp_X(&b); rp_X(&a); } };','Q_X q;'),('struct Q_X { void *a, *b, *c; };','Q_X q;'),('struct Q_X { void *a, *b, *c; }; ','Q_X q;')):
    y=s.replace(q,I+qd).replace('stub_Q_%s q;'%a,m).replace('fn_00b2dfdc(p, 52)','fn_00b2dfdc(p, 112)').replace('_X','_'+a)
    if qd.startswith('struct Q_X { void *a, *b, *c; }'):
      r='rl_%s(q.c); rl_%s(q.b); rl_%s(q.a);'%(a,a,a)
      if qd[-1]==' ': r='rp_%s(&q.c); rp_%s(&q.b); rp_%s(&q.a);'%(a,a,a)
      y=y.replace('::~T_%s() {}'%a,'::~T_%s() { c.clr(); a.clr(); %s }'%(a,r)).replace('~Ar_%s() { clr(); }'%a,'')
    J.append((y,(qd,m)))
  R=run(a,sy%a,J,['-O3']); keep(a,sy%a,'o3',R,J); print([(r[0],J[r[2]][1]) for r in R][:8])
