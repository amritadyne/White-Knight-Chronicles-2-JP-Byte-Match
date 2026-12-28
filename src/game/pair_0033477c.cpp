#include "wkc2.h"
struct K { u32 a : 12; u32 b : 10; u32 c : 6; u32 d : 4; }; struct S { char p[25]; u8 on; u8 y; u8 v; u16 n; u16 y2; K k[32]; u64 t[1]; }; extern "C" static void __attribute__((noinline)) stub_00334740(void* p0, u32 p1, void* p2, u32 p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
extern "C" static void __attribute__((noinline)) stub_00333dd4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_0033477c(S* s, void* a) { s->on = 1; K* k = s->k; for (u16 i = 0; i < s->n; i++, k++) stub_00334740(a, k->a, &s->t[k->b], k->c); u8 v = s->v; stub_00333dd4(s); s->v = v; s->on = 0; return 1; }
}
