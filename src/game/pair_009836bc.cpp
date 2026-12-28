#include "wkc2.h"
typedef vector float vf; inline bool Bl(s64 v) { return v; } struct F { u64 a:1; u64 b:63; }; struct S { char p[52312]; F f; }; struct P { vf z[3]; vf t[5]; }; struct S1 { char p[36]; void* a36; char q[36]; void* a76; char r[180]; void* a260; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[60]; char* a60; char r[44]; S0* o; S1* get() { return o ? o->s : 0; } }; extern "C" extern G* g_009836bc_0; extern "C" P* fn_00bcce40(void*); extern "C" static void __attribute__((noinline)) stub_00983550(S* p0, u8 p1, vf p2, float p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "f"(p3)); }

extern "C" {
extern "C" int fn_009836bc(S* s) { if (Bl(s->f.a)) { s->f.a = 0; S1* b = g_009836bc_0->get(); if (b && b->a36) { P* p = fn_00bcce40(b->a36); if (p) { for (int i = 1; i < 5; i++) stub_00983550(s, i, p->t[i], 1.0f); return 1; } } } return 0; }
}
