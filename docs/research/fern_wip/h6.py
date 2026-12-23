import h4; from h4 import *
import itertools
V=[]
K={'i':'struct K16 { int a, b, c, d; };','v':'struct K16 { int v[4]; };','f':'struct K16 { float a, b, c, d; };','c':'struct K16 { char v[16]; };','m':'struct K16 { int v[2][2]; };','u':'struct K8 { int a, b; };\nstruct K16 { K8 a, b; };','n':'struct K16 { int v[4]; int& operator[](int i) { return v[i]; } K16(const K16& o) { int a = o.v[0], b = o.v[1], c = o.v[2], d = o.v[3]; v[0] = a; v[1] = b; v[2] = c; v[3] = d; } };'}
EP='''extern "C" { void fn_00c60398(void*, const void*); void fn_00c60648(void*, const void*); }
struct K4 { int v[4]; };
struct A1 : Ar<K4> { A1(const A1& o) { fn_00c60398(this, &o); } };
struct A2 : Ar<Op> { A2(const A2& o) { fn_00c60648(this, &o); } };
struct M1 { A1 a; int k; %s };
struct E { u8 b; M1 m; A2 c; %s; };
void f(Ar<E>* t, const E& e) { t->push(e); }
// as ._Z1fP2ArI1EERKS0_ 00c608f0
'''
for k in K:
  for h,(m,v) in enumerate((('','K16 v'),('M1(const M1& o) : a(o.a), k(o.k) {}','K16 v'),('','K16 v'))):
    e=EP%(m,v)
    if h==2: e=e.replace('u8 b; M1 m; A2 c; K16 v;','u8 b; A1 m; int mk; A2 c; K16 v;')
    V.append((k+str(h),W+PL2+OPD+K[k]+'\n'+e))
    V.append((k+str(h)+'z',V[-1][1].replace('Ar() : cap(0), n(0), d(0) {}','Ar() { cap = 0; n = 0; d = 0; }')))
flags(['-O3']); go('00c608f0',V,50,180)
