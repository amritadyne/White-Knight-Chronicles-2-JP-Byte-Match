import os; S=os.environ['S']; from kp import *
W='''#include "wkc2.h"
extern "C" { void fn_00b97664(int) throw(); void fn_00b975e8(int) throw(); void fn_00bae3b8(void*, u32, int); extern int g_cnt_X; }
struct Lk_X { int k; Lk_X(int n) : k(n) { fn_00b97664(k); } ~Lk_X() { fn_00b975e8(k); } };
struct Sb_X { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); } };
struct Ib_X { virtual ~Ib_X(); int stdstr; u32 st, ex, fl; u32 pr, wi, a, b; void* loc; int rdstate() const { return st; } bool fail() const { return (rdstate() & 6) != 0; } void clear(int s, bool r) { fn_00bae3b8(this, s, r); } void setstate(int s, bool r = false) { @SET } };
struct Is_X : Ib_X { Sb_X* sb; void* tie; char f; Sb_X* rdbuf() const { return sb; } };
struct Os_X : virtual Is_X { Os_X(); virtual ~Os_X(); Os_X& flush() { @FL return *this; } };
extern Os_X g_os_X[3];
struct W_X { ~W_X(); };
'''
FL=['if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) Is_X::setstate(4);','int s = 0; if (!Is_X::fail() && Is_X::rdbuf()->pubsync() == -1) s |= 4; Is_X::setstate(s);']
ST=['if (s != 0) clear((int)st | s, r);','clear((int)st | s, r);']
B=['W_X::~W_X() { bool l; { Lk_X k(2); l = --g_cnt_X == 0; } if (l) { g_os_X[0].flush(); g_os_X[1].flush(); g_os_X[2].flush(); } }',
'W_X::~W_X() { { Lk_X k(2); if (--g_cnt_X != 0) return; } g_os_X[0].flush(); g_os_X[1].flush(); g_os_X[2].flush(); }']
J=[]
for a in range(2):
 for b in range(2):
  for c in range(2): J.append(((W.replace('@SET',ST[b]).replace('@FL',FL[a])+B[c]+'\n').replace('_X','_00bb3d74'),(a,b,c)))
R=run('00bb3d74','_ZN12W_00bb3d74D1Ev'.replace('12W','10W'),J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:9]); open(S+'/w1.cpp','w').write(J[R[0][2]][0])
