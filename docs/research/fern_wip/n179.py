import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00c8f930'; s=rd('hk3_00c90408').replace('00c90408',a); i=s.index('void Tm_%s::f3('%a); H=s[:i]
J=[(H+'void Tm_X::dc(void* p, int n, Cl cl) { dx(p, n, cl); }\n'.replace('X',a),0)]
J+=[(H.replace('const int r = rw(n); if (m_40[r].m_4 >= m_36) fu(r, p, cl); else m_40[r].put(p);','const int r = rw(n); if (m_40[r].m_4 < m_36) m_40[r].put(p); else fu(r, p, cl);')+'void Tm_X::dc(void* p, int n, Cl cl) { dx(p, n, cl); }\n'.replace('X',a),1)]
sy='_ZN11Tm_%s2dcEPvi2Cl'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00e51ef4'; s=rd('hk3_00e52434').replace('00e52434',a); i=s.index('void f_%s('%a); H=s[:i]; J=[]
H=H.replace('Cm_X(int t) { m_0 = t; m_16 = 32; }'.replace('X',a),'float m_32, m_36; u32 zz[1]; Cm_X(float a, float b) { m_0 = 23; m_16 = 48; m_32 = a; m_36 = b; }'.replace('X',a)).replace('alr(MT, 2, 44)','alr(MT, 3, 44)')
for ck in ('Cm_X* m = fn_00e3b2f0(*w, 23); if (m) { m->m_32 = x; m->m_36 = y; } else { fn_00e3c220(*w, c, new Cm_X(x, y)); }','Cm_X* m = fn_00e3b2f0(*w, 23); if (m) { m->m_36 = y; m->m_32 = x; } else { fn_00e3c220(*w, c, new Cm_X(x, y)); }','Cm_X* m = fn_00e3b2f0(*w, 23); if (!m) { fn_00e3c220(*w, c, new Cm_X(x, y)); } else { m->m_32 = x; m->m_36 = y; }'):
 for nm in ('TtSetStaticFric',):
  for c in ('float a, float b','const float& a, const float& b'):
   J.append((H.replace('Cm_%s(float a, float b)'%a,'Cm_%s(%s)'%(a,c))+('void f_X(Mg_X* g, float x, float y, Co_X* c) { Wo_X* w = g->ci(); if (w) { c->ds(); tm("%s"); %s tm("Et"); } }\n'%(nm,ck)).replace('_X','_'+a),(ck,c)))
sy='_Z10f_%sP11Mg_%sffP11Co_%s'%(a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
