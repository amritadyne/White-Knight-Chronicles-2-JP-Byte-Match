#include "wkc2.h"
struct E; struct S; struct O { virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void w7(); virtual void w8(); virtual void w9(); virtual void w10(); virtual void w11(); virtual void w12(); virtual void w13(); virtual void w14(); virtual void w15(); virtual void w16(); virtual void w17(); virtual void w18(); virtual void w19(); virtual void v80(u8*, S*, E*); };
struct E { int k0; O* k4; int k8, k12; float f16; u8 b20; int k24, k28, k32, k36; }; struct S { char p[544]; E e[72]; E* at(int i) { return &e[i]; } };
extern "C" static void __attribute__((noinline)) stub_00043830(S* p0, E* p1, u8* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" void fn_0005e0ec(S*, S*, s16);
extern "C" int fn_00045f7c(S* s, int f) { E* e = s->e; for (int i = 0; i < 72; i++, e++) { if (e->b20) continue; if (e->k36 != 1 && (u32)(e->k8 - 2) > 2) continue; if (e->f16 <= 0.0f) continue; u8 c = 0; u8 d; if (!e->k4) continue; e->k4->v80(&c, s, e); if (c) continue; stub_00043830(s, e, &d); } fn_0005e0ec(s, s, f); return 0; }
