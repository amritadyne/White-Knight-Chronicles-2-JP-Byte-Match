import os; S=os.environ['S']; from kp import *
s=open(S+'/n283.py').read(); exec(s[:s.index('\nJ=[]\n')])
FL+=['if (Is_X::fail()) return *this; int r = Is_X::rdbuf()->pubsync(); if (r == -1) Is_X::setstate(4); return *this;',
'if (Is_X::fail()) return *this; if (Is_X::rdbuf()->pubsync() != -1) return *this; Is_X::setstate(4); return *this;',
'if (Is_X::fail()) return *this; Sb_X* b = Is_X::rdbuf(); if (b->pubsync() == -1) Is_X::setstate(4); return *this;',
'int s = 0; if (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() == -1) s = 4; } Is_X::setstate(s); return *this;',
'int s; if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) s = 4; else s = 0; Is_X::setstate(s); return *this;',
'bool b = false; if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) b = true; if (b) Is_X::setstate(4); return *this;']
G=[A01+'|'+X[2],X[0]+'|'+A12,A+'|',X[0]+'|'+X[1]+'|'+X[2],A01+'|'+X[2]+'|']
T=['if (l) { %s }','if (l == true) { %s }','if (l != false) { %s }']
J=[]
for g in range(len(G)):
 for f in range(len(FL)):
  for t in range(1):
   h=hd.replace(F,FL[f])
   if f==2: h=h.replace('Os_X& flush()','void flush()')
   for c in range(2):
    b='W_X::~W_X() { bool l; '+(C if not c else 'l = d_X();')+' '+' '.join(T[t]%x for x in G[g].split('|'))+' }\n'
    b='static inline bool d_X() { Lk_X k(2); if (--g_cnt_X == 0) return true; return false; }\n'+b
    J.append(((h+b).replace('_X','_00bb3d74'),(g,f,c)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:20]); open(S+'/w5.cpp','w').write(J[R[0][2]][0])
