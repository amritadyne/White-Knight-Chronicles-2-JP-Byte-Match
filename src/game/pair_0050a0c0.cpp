#include "wkc2.h"
struct U { char p[3608]; u8 k3608; }; struct W0 { char p[513]; u8 k513; }; struct M4 { char p[6716]; u32 k6716; }; struct HH { W0* a; M4* b; }; extern HH* g_014fae3c; struct S { u32 k0; char k4[1276]; struct { u32 vt; u64 b0 : 5; bool b5 : 1; u64 z : 26; char p[148]; } k1280; u32 z1440; struct Z { char p[20]; u8 a, b; void off() { a = 0; b = 0; } } k1444; };
extern "C" static void __attribute__((noinline)) stub_005089c4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00509ef8(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" void fn_004e8b30(void*, u32, int);
extern "C" U* fn_002e3f84(W0*);
extern "C" void fn_000c09dc(void*, int, int, int, int, int);
extern "C" void fn_00167fe8(M4*);
extern "C" void fn_00170d78(M4*);
extern "C" void fn_00166158(M4*);
extern "C" void fn_002e829c(W0*, int, int);
extern "C" void fn_002f45d4(W0*);
extern "C" void fn_0050a0c0(S* s, u32 a) { if (s->k1280.b5) { g_014fae3c->a->k513 = 0; stub_00509ef8(s, 1); M4* m = g_014fae3c->b; fn_00167fe8(m); fn_00170d78(m); fn_00166158(m); W0* w = g_014fae3c->a; fn_002e829c(w, 0, 0); g_014fae3c->b->k6716 = 0; fn_002f45d4(w); } stub_005089c4(s); fn_004e8b30(&s->k1280, a, 0); U* u = fn_002e3f84(g_014fae3c->a); if (u) u->k3608 = 0; s->k1444.off(); fn_000c09dc(s->k4, 8, 326, 0, 0, 5); }
