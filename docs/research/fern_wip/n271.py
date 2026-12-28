import os; S=os.environ['S']; from kp import *
W='''#include "wkc2.h"
extern "C" { void fn_00b97664(int) throw(); void fn_00b975e8(int) throw(); void fn_00bae3b8(void*, u32, int); extern int g_cnt_X; }
struct Lk_X { int k; Lk_X(int n) : k(n) { fn_00b97664(k); } ~Lk_X() { fn_00b975e8(k); } };
struct Sb_X { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); } };
struct Ib_X { virtual ~Ib_X(); int stdstr; u32 st, ex, fl; u32 pr, wi, a, b; void* loc; int rdstate() const { return st; } bool fail() const { return (rdstate() & 6) != 0; } void clear(int s, bool r) { fn_00bae3b8(this, s, r); } void setstate(int s, bool r = false) { @SET } };
struct Is_X : Ib_X { Sb_X* sb; void* tie; char f; Sb_X* rdbuf() const { return sb; } };
struct Os_X { int* vt; char m[52]; Is_X* is() { return (Is_X*)((char*)this + vt[-3]); } Os_X& flush() { @FL return *this; } };
@G
struct W_X { ~W_X(); };
'''
FL=['if (!is()->fail() && is()->rdbuf()->pubsync() == -1) is()->setstate(4);','int s = 0; if (!is()->fail() && is()->rdbuf()->pubsync() == -1) s |= 4; is()->setstate(s);']
ST=['if (s != 0) clear((int)st | s, r);','clear((int)st | s, r);']
B=['W_X::~W_X() { bool l; { Lk_X k(2); l = --g_cnt_X == 0; } if (l) { @O0.flush(); @O1.flush(); @O2.flush(); } }',
'W_X::~W_X() { { Lk_X k(2); if (--g_cnt_X != 0) return; } @O0.flush(); @O1.flush(); @O2.flush(); }']
O=lambda i:'@O%d.flush(); '%i
F3=O(0)+O(1)+O(2)
B+=['W_X::~W_X() { int n; { Lk_X k(2); n = --g_cnt_X; } if (n == 0) { '+F3+'} }','W_X::~W_X() { int n; { Lk_X k(2); n = --g_cnt_X; } if (n != 0) return; '+F3+'}','W_X::~W_X() { { Lk_X k(2); --g_cnt_X; if (g_cnt_X != 0) return; } '+F3+'}',
'static inline bool dn_X() { Lk_X k(2); return --g_cnt_X == 0; }\nW_X::~W_X() { if (dn_X()) { '+F3+'} }','W_X::~W_X() { bool l = false; { Lk_X k(2); if (--g_cnt_X == 0) l = true; } if (l) { '+F3+'} }','W_X::~W_X() { bool l; { Lk_X k(2); l = 0 < --g_cnt_X; } if (l) return; '+F3+'}']

J=[]
G=[('Os_X g_om_X[3];','g_om_X[%d]'),('struct { Os_X o[3]; } g_om_X;','g_om_X.o[%d]'),('extern Os_X g_om_X[3];','g_om_X[%d]'),('struct { Os_X o0, o1, o2; } g_om_X;','g_om_X.o%d')]
for a in range(2):
 for b in range(2):
  for c in range(8):
   for d in range(4):
    t=W.replace('@SET',ST[b]).replace('@FL',FL[a]).replace('@G',G[d][0])+B[c]+'\n'
    for i in range(3): t=t.replace('@O%d'%i,G[d][1]%i)
    J.append((t.replace('_X','_00bb3d74'),(a,b,c,d)))
R=run('00bb3d74','_ZN12W_00bb3d74D1Ev'.replace('12W','10W'),J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:9]); open(S+'/w1.cpp','w').write(J[R[0][2]][0])
