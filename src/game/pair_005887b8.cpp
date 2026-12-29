#include "wkc2.h"
struct E { char p[28]; }; struct Vc { E e[64]; int n; E* back() { return &e[n - 1]; } }; struct T { u32 a, b; struct W** k8; char p[20]; struct M* k32; char p2[800]; char k836[252]; Vc k1088; char q[2576]; u8 k5460; u8 q1[5]; u16 k5466; }; struct A { T* k0; }; struct W { char p[127696]; struct M2* k; }; struct H { E* p; };
extern "C" bool fn_005c1dc4(H*);
extern "C" struct X1* fn_005a4cc0();
extern "C" void fn_005612dc(M2*, M*, u8*, char*, X1*);
extern "C" void fn_005c0934(E*, int);
extern "C" void fn_005887b8(struct S* s, A* a) { T* t = a->k0; M2* m = (*t->k8)->k; if (t->k1088.n == 0) return; E* e = t->k1088.back(); H h; h.p = e; if (fn_005c1dc4(&h)) return; M* b = a->k0->k32; u8 buf[8]; fn_005612dc(m, b, buf, t->k836, fn_005a4cc0()); if (a->k0->k5460 || buf[0]) fn_005c0934(e, 0); else fn_005c0934(e, 4); }
