#include "wkc2.h"
struct E { char p[28]; }; struct Vc { E e[64]; int n; E* back() { return &e[n - 1]; } }; struct T { u32 a, b; struct W** k8; char p[20]; struct M* k32; char p2[800]; char k836[252]; Vc k1088; char q[2576]; u8 k5460; u8 q1[5]; u16 k5466; }; struct A { T* k0; }; struct W { char p[127696]; struct M2* k; }; struct H { E* p; };
struct S { u32 a, b; struct Y* k8; };
extern "C" bool fn_005c1e04(H*);
extern "C" int fn_005c1b0c(H*);
extern "C" s16 fn_00431684(Y**, int);
extern "C" void fn_005c1f14(E*, int);
extern "C" void fn_0058951c(S* s, A* a) { T* t = a->k0; if (t->k1088.n == 0) return; Y* y = s->k8; E* e = t->k1088.back(); H h; h.p = e; if (fn_005c1e04(&h)) return; int m = fn_005c1b0c(&h); int c = fn_00431684(&y, 0); int v = (int)((float)m * ((float)c / 100.0f)); fn_005c1f14(e, v); a->k0->k5466 -= v; }
