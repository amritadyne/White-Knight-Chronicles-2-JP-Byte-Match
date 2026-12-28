import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *; import loc
O=['-O2']; D='__asm__("fn_0102b6a4")'
def go(a,sy,bodies,dt=D,sub=()):
  J=[]
  for th in (0,1):
   for ai in (0,1):
    for c in ('m_r < (u32)-1','m_r != (u32)-1'):
     for k,b in enumerate(bodies):
      h=loc.base(th,ai,'grow',c).replace('@D',dt)
      for u,v in sub: h=h.replace(u,v)
      J.append(((h+b+'\n').replace('_X','_'+a),(th,ai,c,k)))
  sy=sy.replace('X',a); R=run(a,sy,J,O); keep(a,sy,'u2',R,J)
W=sys.argv[1:]
def w(a): return not W or a in W
if w('00bb22b8'): go('00bb22b8','_ZN11Lc_XC1Ei',['Lc_X::Lc_X(int) { Li_X::init(); p = new Li_X(true); }','Lc_X::Lc_X(int) : p((Li_X::init(), new Li_X(true))) {}'],sub=[('Lc_X(const Lc_X& o);','Lc_X(int);')])
if w('00bb09e8'): go('00bb09e8','_ZN11Lc_XD1Ev',['Lc_X::~Lc_X() { if (p != 0) delete p->dec(); }','Lc_X::~Lc_X() { if (p) { Fc_X* q = p->dec(); if (q) delete q; } }','Lc_X::~Lc_X() { Fc_X* f = p; if (f) delete f->dec(); }'],dt='')
DL='Li_X::~Li_X() { { Lk_X l(0); for (sz n = m_n; 0 < n; ) { if (m_v[--n] != 0) delete m_v[n]->dec(); } fn_00ba0fcc(m_v); } }'
DV=[DL,DL.replace('{ { Lk_X','{ Lk_X').replace('} }','}',1) if 0 else DL.replace('sz n','u32 n'),'Li_X::~Li_X() { Lk_X l(0); for (sz n = m_n; 0 < n; ) if (m_v[--n] != 0) delete m_v[n]->dec(); fn_00ba0fcc(m_v); }']
if w('00bb1158'): go('00bb1158','_ZN11Li_XD1Ev',DV); go('00bb1338','_ZN11Li_XD1Ev',DV); go('00bb1518','_ZN11Li_XD0Ev',DV)
if w('00bb0f00'):
  B='struct Lf_X { Lk_X l; u32 z[21]; Ss o, n; ~Lf_X(); };\n'
  V=[B+'Lf_X::~Lf_X() { if (0 < o.m_n) fn_00bbece4(63, o.my()); }',B+'Lf_X::~Lf_X() { if (o.m_n != 0) fn_00bbece4(63, o.my()); }']
  go('00bb0f00','_ZN11Lf_XD1Ev',V); go('00bb102c','_ZN11Lf_XD1Ev',V)
if w('00bb6fc0'):
  G='Lc_X Lc_X::global(const Lc_X& l) { Lc_X old; { Lk_X k(0); Li_X* q = (Li_X*)fn_00bc00b0(); if (l.p != q) { delete q->dec(); fn_00bb0bc8(l.p); l.p->inc(); int c = l.p->m_c & 63; if (c == 63) fn_00bbece4(63, l.p->m_nm.my()); else for (int i = 1; i <= 6; ++i) if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, l.p->m_nm.my()); } } return old; }'
  go('00bb6fc0','_ZN11Lc_X6globalERKS_',[G,G.replace('{ Lc_X old; { Lk_X k(0);','{ Lc_X old; Lk_X k(0); {')])
