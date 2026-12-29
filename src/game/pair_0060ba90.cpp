#include "wkc2.h"
struct EE { char p[76]; u32 k76; u32 k80; struct X4* k84; char p1[184]; struct R2* k272; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p0[108]; E8* k108; struct S2* k112; }; extern W1* g_014a54b8;
struct S; struct N; struct S5; struct Y;
extern "C" int fn_0004dfc8(N*, Y*, int, int, int);
extern "C" static void __attribute__((noinline)) stub_0060950c(S* p0, N* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" u16 fn_003fa250(R2*);
extern "C" int fn_005f49e8(S5*, int, int, int);
extern "C" int fn_005f2780(S5*, u32, int);
extern "C" int fn_0004365c(N*, S*);
extern "C" int fn_005eef7c(S5*, u32);
extern u32 g_011aff30;
extern "C" u32 fn_000769b4(u32*, const char*, int, int, int, int);
struct N { char p[404]; Y* k404; }; struct E { u32 k0, k4; }; struct S { char p[36]; S5* k36; };
extern "C" int fn_0060ba90(S* s, int z, N* n, E* e) { if (n) { Y* y = n->k404; if (s->k36 && e) { fn_0004dfc8(n, y, 528, 1, 0); stub_0060950c(s, n, -1); R2* r = g_014a54b8->k108->k8->k272; if (r && fn_003fa250(r) == 1) fn_005eef7c(s->k36, fn_000769b4(&g_011aff30, "mm_wq_list_infobar_00", 0, -1, 0, 0)); else fn_005f49e8(s->k36, 48, 0, 0); u32 v = e->k4; fn_005f2780(s->k36, v, 2); fn_0004365c(n, s); } } return 1; }
