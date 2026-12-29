#include "wkc2.h"
struct T { char p[28]; }; struct St { T t[64]; int n; T* back() { return &t[n - 1]; } }; struct P8; struct K16 { char p[8]; u16 h8; }; struct P { char p[8]; P8* k8; char q[4]; K16* k16; char r[1068]; St st; }; struct B { P* k0; }; struct M4; struct AK { u32 k0; M4* k4; }; struct A { char p[16]; AK* k16; }; struct QQ; struct MM { int k0; u32 k4; float f8; }; struct H { T* p; }; struct H2 { u32 v; };
extern "C" QQ* fn_005a28fc(A*);
extern "C" u16 fn_005c0904(H*);
extern "C" u8 fn_005c1e64(H*);
extern "C" MM* fn_0042725c(QQ*, M4*);
extern "C" void fn_005608f0(P8*, H2*, int);
extern "C" void fn_005a2578(H2*, u16);
extern "C" void fn_005a265c(H2*, u16);
extern "C" void fn_005a1b64(H2*, float);
extern "C" void fn_0059a1f4(H2*, int);
extern "C" void fn_005a1b4c(H2*, int);
extern "C" void fn_005a191c(H2*, AK*);
extern "C" void fn_00563fa4(P8*, H2*, int);

extern "C" void fn_0058ab4c(A* a, B* b) { H2 l; H h; P8* k = b->k0->k8; u16 z = b->k0->k16->h8; QQ* q = fn_005a28fc(a); AK* w = a->k16; if (!w) return; h.p = b->k0->st.back(); u16 x = fn_005c0904(&h); if (!x) return; if (!fn_005c1e64(&h)) return; MM* m = fn_0042725c(q, w->k4); l.v = 0; fn_005608f0(k, &l, 0); fn_005a2578(&l, x); if (m->k0 == 0x16fac8d0) fn_005a265c(&l, z); fn_005a1b64(&l, m->f8); fn_0059a1f4(&l, 1); fn_005a1b4c(&l, 0); fn_005a191c(&l, w); fn_00563fa4(k, &l, 0); }
