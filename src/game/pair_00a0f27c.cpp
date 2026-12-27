#include "wkc2.h"
struct S { int z[4]; u32 a, n; }; struct G { char p[260]; u32 x; };
extern G* g_01531660; extern "C" { static u8* __attribute__((noinline)) stub_00a0ed20(int p0) { u8* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" void fn_00a0f27c(S* s) { if (s && s->a < g_01531660->x) { for (u32 i = 0; i < s->n; i++) { u8* e = stub_00a0ed20(s->a + i); if (e) *e = 1; } } }
