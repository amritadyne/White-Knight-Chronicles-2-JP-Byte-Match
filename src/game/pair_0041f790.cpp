#include "wkc2.h"
struct S1 { char p[264]; void* m; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[108]; S0* o; void* get() { if (o && o->s) return o->s->m; return 0; } }; extern "C" { extern G* g_0041f790_0; u32 fn_003d5594(void*, int); } extern "C" static int __attribute__((noinline)) stub_0041ee50(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_0041f790(void* s) { int n = stub_0041ee50(s) + 1; void* m = g_0041f790_0->get(); if (!m || !n) return 0; u32 c = 0; for (int i = 0; i != n; i++) c += (fn_003d5594(m, i) >> 7) & 1; return c; }
}
