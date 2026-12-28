#include "wkc2.h"
struct E { char p[10]; u16 t; char q[192]; }; struct Q { char p[3152]; E e[16]; }; struct S { Q* q; }; extern "C" static s8 __attribute__((noinline)) stub_005708c4(S* p0, u32 p1) { s8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void fn_00570b10(S* s, int i, float t) { if (stub_005708c4(s, (int)i) == 2) return; u16 v; if (t > 15.0f) v = 15000; else if (t < 0.0f) v = 0; else v = t * 1000.0f; s->q->e[i].t = v; }
}
