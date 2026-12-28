import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e02e80'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('void SP_%s::p('%a); J=[]
for tf in ('struct Tf_X { hkV_X c[4]; void set(const Tf_X& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; c[3] = o.c[3]; } };','struct Ro_X { hkV_X c[3]; Ro_X& operator=(const Ro_X& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; return *this; } }; struct Tf_X { hkV_X c[4]; void set(const Tf_X& o) { *(Ro_X*)this = *(const Ro_X*)&o; c[3] = o.c[3]; } };','struct Tf_X { hkV_X c[4]; void set(const Tf_X& o) { *this = o; } };','struct Tf_X { hkV_X c[4]; void set(const Tf_X& o) { const Tf_X* q = &o; c[0].q = q->c[0].q; c[1].q = q->c[1].q; c[2].q = q->c[2].q; c[3].q = q->c[3].q; } };','struct Tf_X { hkV_X c[4]; void set(const Tf_X& o) { cc(&c[0], &o.c[0]); cc(&c[1], &o.c[1]); cc(&c[2], &o.c[2]); cc(&c[3], &o.c[3]); } };','struct Tf_X { hkV_X c[4]; void set(const Tf_X& o) { V4* d = (V4*)this; const V4* s = (const V4*)&o; d[0] = s[0]; d[1] = s[1]; d[2] = s[2]; d[3] = s[3]; } };'):
 for asg in ('','hkV_X& operator=(const hkV_X& o) { q = o.q; return *this; } hkV_X() {} '):
  for c in ('m_160.set(t);','Tf_X& u = m_160; u.set(t);','st(m_160, t);'):
   for u in ('m_16->x(t, ','m_16->x(m_160, '):
    y=x[:i].replace('struct Tf_%s { hkV_%s c[4]; };'%(a,a),'static inline void cc(hkV_X* a, const hkV_X* b) { a->q = b->q; } '+tf+' static inline void st(Tf_X& a, const Tf_X& b) { a.set(b); }').replace('struct hkV_%s { V4 q;'%a,'struct hkV_%s { V4 q; %s'%(a,asg))
    J.append(((y+'void SP_X::p(const Tf_X& t) { %s Aa_X b; if (m_8) { %s m_8->m_116->m_32 * 0.5f, b); sb(b); } }\n'%(c,u)).replace('_X','_'+a),(tf[:90],asg,c,u)))
sy='_ZN11SP_%s1pERK11Tf_%s'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
