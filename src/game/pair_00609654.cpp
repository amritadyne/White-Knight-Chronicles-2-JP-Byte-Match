#include "wkc2.h"
struct EE { char p[76]; void* k76; u32 k80; struct X4* k84; char p1[184]; struct R2* k272; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p0[108]; E8* k108; struct S2* k112; }; extern W1* g_014a54b8;
struct S5; struct X; struct Y; struct D1;
struct C { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual X* v4(); virtual void v5(); virtual void v6(); virtual X* v7(int);  };
extern "C" C* fn_00bc7b00(u32, int);
extern "C" Y* fn_00401cf4(R2*, X*, int);
extern "C" C* fn_003e45c4(Y*, u32);
extern "C" void fn_005f328c(S5*, X*, D1*, int);
extern u32 g_0135b648, g_0135b660;
extern "C" D1* fn_00bc3e60(C*, void*, void*, int);
struct Tb { u32 k0; u32 a[8]; }; struct S { char p[36]; S5* k36; char p1[1546]; u8 b1586; char p2[765]; Tb t; u32 k2388; };
extern "C" void fn_00609654(S* s, int z, s16 i) { if (!g_014a54b8->k108) return; EE* e = g_014a54b8->k108->k8; if (!e) return; if (!e->k76) return; R2* r = e->k272; if (!r) return; C* o = fn_00bc7b00(s->k2388, 0); if (!o) return; Y* y = fn_00401cf4(r, o->v7(0), 0); if (!y) return; C* c = fn_003e45c4(y, s->t.a[i]); X* a = c ? c->v4() : 0; fn_005f328c(s->k36, a, c ? fn_00bc3e60(c, &g_0135b660, &g_0135b648, 0) : 0, 0); s->b1586 = 0; }
