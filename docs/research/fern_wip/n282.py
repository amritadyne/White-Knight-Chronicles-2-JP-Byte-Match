import os,random,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/w2.cpp').read(); L=s.rstrip().split('\n'); hd='\n'.join(L[:-3])+'\n'; hd=hd.replace('_00bb3d74','_X')
F='if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); return *this;'
C='{ Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; }'
X=['g_om_X[%d].flush();'%i for i in range(3)]; A=' '.join(X)
BS=['W_X::~W_X() { bool l; %s if (l) { %s } }'%(C,A),
'W_X::~W_X() { bool l; %s if (l) { %s return; } }'%(C,A),
'static inline void z() { %s }\nW_X::~W_X() { bool l; %s if (l) z(); }'%(A,C),
'struct M_X { ~M_X() { bool l; %s if (l) { %s } } };\nstruct W2_X { M_X m; ~W2_X() {} };\nW_X::~W_X() { ((W2_X*)this)->~W2_X(); }'%(C,A),
'struct M_X { ~M_X() { %s } };\nW_X::~W_X() { bool l; %s if (l) { M_X m; %s } }'%(X[2],C,X[0]+X[1]),
'W_X::~W_X() { bool l; %s if (!l) goto e; %s e: ; }'%(C,A),
'W_X::~W_X() { bool l; %s do { if (!l) break; %s } while (0); }'%(C,A),
'W_X::~W_X() { bool l; %s if (l) { %s } l = false; if (l) fn_00b975e8(3); }'%(C,A),
'W_X::~W_X() { bool l; %s if (l) { %s if (g_om_X[2].fail()) return; } }'%(C,A),
'W_X::~W_X() { bool l; %s if (l) { int q = 0; q += g_om_X[0].flush().fail(); q += g_om_X[1].flush().fail(); q += g_om_X[2].flush().fail(); } }'%(C),
'W_X::~W_X() { bool l; %s while (l) { %s l = false; } }'%(C,A),
'W_X::~W_X() { bool l; %s if (l) { %s } if (this == 0) return; }'%(C,A),
'W_X::~W_X() { bool l; %s if (l) { %s } if (l) return; }'%(C,A),
'W_X::~W_X() { bool l; %s if (l) %s if (l) %s if (l) %s }'%(C,*X),
'W_X::~W_X() { bool l; %s if (l) { %s } else l = true; if (!l) return; }'%(C,A),
]
FL=[F,'if (Is_X::fail()) return *this; if (Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); return *this;',F.replace('return *this;',''),
'int s = 0; if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) s |= 4; Is_X::setstate(s); return *this;','if (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() != -1) return *this; Is_X::setstate(4); } return *this;',
'if (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() == -1) { Is_X::setstate(4); return *this; } } return *this;',
'if (!Is_X::fail()) { if (Is_X::rdbuf()->pubsync() == -1) { Is_X::setstate(4); return *this; } return *this; } return *this;']
J=[]
for b in range(len(BS)):
 for f in range(len(FL)):
   h=hd.replace(F,FL[f])
   if f==2: h=h.replace('Os_X& flush()','void flush()')
   J.append(((h+BS[b]+'\n').replace('_X','_00bb3d74'),(b,f)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R]); open(S+'/w4.cpp','w').write(J[R[0][2]][0])
