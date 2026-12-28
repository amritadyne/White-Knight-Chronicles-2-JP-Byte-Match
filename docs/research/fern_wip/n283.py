import os,random,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/w2.cpp').read(); L=s.rstrip().split('\n'); hd='\n'.join(L[:-3])+'\n'; hd=hd.replace('_00bb3d74','_X')
F='if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4); return *this;'
C='{ Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; }'
X=['g_om_X[%d].flush();'%i for i in range(3)]; A=' '.join(X)
A01=X[0]+X[1]; A12=X[1]+X[2]
D='W_X::~W_X() { bool l; '+C+' '
BS=[D+'if (l) { %s } if (l) { %s } }'%(A01,X[2]),D+'if (l) { %s } if (l) { %s } }'%(X[0],A12),D+'if (l) { %s if (l) { %s } }'%(A,'} ')+'}',D+'if (l) { %s } if (!l) return; %s }'%(A01,X[2]),
D+'if (!l) return; %s if (l) %s }'%(A01,X[2]),D+'if (!l) return; %s if (!l) return; %s }'%(A01,X[2]),
D+'if (l) { %s } if (l) { l = false; } }'%A, D+'if (l) { %s } if (g_cnt_X == 0) return; }'%A,D+'if (l) { %s } if (g_cnt_X == 0) l = false; }'%A,
D+'if (l) { %s } if (&g_om_X[0] == 0) fn_00b975e8(1); }'%A,
D+'if (l) { %s } int i; for (i = 0; i < 0; ++i) fn_00b975e8(1); }'%A,
D+'if (l) { %s fe(); } }'%A,D+'if (l) { %s } fe(); }'%A,D+'if (l) { %s Lz_X z; } }'%A,D+'Lz_X z; if (l) { %s } }'%A,
D+'if (l) { %s } l = l ? false : true; if (this && l) l = false; }'%A,
D+'if (l) { %s } volatile int zz; }'%A,
D+'if (l) { %s } ; if (l && this != 0) l = false; else l = true; }'%A]
BS=['static inline void fe() { int i = 3; if (i < 2) fn_00b975e8(1); }\nstruct Lz_X { int k; Lz_X() : k(9) {} ~Lz_X() { if (k < 8) fn_00b975e8(k); } };\n'+b for b in BS]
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
