#include "wkc2.h"
struct E { u32 z[8]; u32 k; u32 y; }; struct S { char p[3384]; E e[5]; u8 n; }; struct K { u32 z; u32 k; }; struct R { u32 z[3]; u32 k; }; extern "C" static R* __attribute__((noinline)) stub_00527334(S* p0, u32 p1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" E* fn_005273b0(S* s, K* k) { if (!k) return 0; R* r = stub_00527334(s, k->k); if (!r) return 0; E* e = s->e; for (u8 i = 0; i != s->n; i++, e++) if (e->k == r->k) return e; return 0; }
}
