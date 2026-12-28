import os,random,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/w2.cpp').read(); L=s.rstrip().split('\n'); hd='\n'.join(L[:-3])+'\n'
B='W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) { g_om_X[0].flush(); g_om_X[1].flush(); g_om_X[2].flush(); } }'
F='if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); return *this;'
hd=hd.replace('_00bb3d74','_X'); assert F in hd
BS=[B,B.replace('bool l;','bool l = false;').replace(' else l = false;',''),B.replace('{ bool','try { bool')+' catch (...) { }',B.replace('{ bool','try { bool')+' catch (...) { throw; }',
B.replace('W_X::~W_X()','static inline void z()')+'\nW_X::~W_X() { z(); }',B.replace('W_X::~W_X()','static inline void z() throw()')+'\nW_X::~W_X() { z(); }',
B.replace('g_om_X[0]','if (&g_om_X[0]) g_om_X[0]'),
B.replace('{ bool','{ if (this == 0) return; bool')]
FL=[F,'int s = 0; try { if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) s |= 4; } catch (...) { throw; } Is_X::setstate(s); return *this;',
'if (!Is_X::fail()) { Sb_X* b = Is_X::rdbuf(); if (b->pubsync() == -1) Is_X::setstate(4); } return *this;',
'while (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); break; } return *this;',
'do { if (Is_X::fail()) break; if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); } while (0); return *this;',
'if (!Is_X::fail() && Is_X::rdbuf()->pubsync() < 0) Is_X::setstate(4); return *this;',
'switch (Is_X::fail()) { case false: if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); } return *this;']
TH=[(1,1,0),(0,0,0),(1,0,0),(0,1,0),(1,1,1)]
J=[]
for b in range(len(BS)):
 for f in range(len(FL)):
  for t in range(5):
   for g in range(2):
    h=hd.replace(F,FL[f]); th=['throw()' if x else '' for x in TH[t]]
    h=h.replace('fn_00b97664(int) throw()','fn_00b97664(int) '+th[0]).replace('fn_00b975e8(int) throw()','fn_00b975e8(int) '+th[1]).replace('fn_00bae3b8(void*, u32, int)','fn_00bae3b8(void*, u32, int) '+th[2])
    if g: h=h.replace('Os_X g_om_X[3];','extern Os_X g_om_X[3]; Os_X g_om_X[3];').replace('int k; Lk_X(int n) : k(n) { fn_00b97664(k); } ~Lk_X() { fn_00b975e8(k); }','Lk_X(int n) { fn_00b97664(2); } ~Lk_X() { fn_00b975e8(2); }')
    J.append(((h+BS[b]+'\n').replace('_X','_00bb3d74'),(b,f,t,g)))
random.seed(1); random.shuffle(J); J=J[:360]
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:10],sorted({(x[0],)+J[x[2]][1][:2] for x in R})[:40]); open(S+'/w4.cpp','w').write(J[R[0][2]][0])
