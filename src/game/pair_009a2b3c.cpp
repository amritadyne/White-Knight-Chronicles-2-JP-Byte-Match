#include "wkc2.h"
#include "wkc2.h"
struct R { char z[64]; void* h; u32 k; char z1[8]; }; struct T9 { R* r; s16 z; u16 n; }; struct M { char z[36]; T9 t; }; struct G5 { int z[2]; R* cur; M* m; }; extern G5 g_0152ddd8; extern char g_011aff30[];
extern "C" { static void __attribute__((noinline)) stub_0099d074(R* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static const char* __attribute__((noinline)) stub_0099dfb0(M* p0, void* p1) { const char* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { void* fn_00bca9a0(void*); u32 fn_00bc86f0(void*, const char*, int, int, int, int); }
extern "C" int fn_009a2b3c(void* a) { T9* t = &g_0152ddd8.m->t; if (t->r) { R* r = &t->r[t->n]; if (r) { void* p = fn_00bca9a0(a); stub_0099d074(r); const char* n = stub_0099dfb0(g_0152ddd8.m, p); r->h = (void*)n; r->k = fn_00bc86f0(g_011aff30, n, 0, -1, 0, 0); g_0152ddd8.cur = r; return 1; } } return 0; }
