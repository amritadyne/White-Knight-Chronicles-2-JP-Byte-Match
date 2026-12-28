#include "wkc2.h"
struct E { u32 k; u32 v; u32 y[2]; }; struct TT { u32 z[2]; u32 x[9]; u32 n; char p[44]; u32 m; char q[56]; E* e; E* at() { if (n < m && e) return &e[n]; return 0; } }; extern "C" { void* fn_005b0908(void*); void* fn_005b05c8(void*); u32 fn_005afd48(void*, void*); u32 fn_005afc08(void*); } extern "C" static TT* __attribute__((noinline)) stub_005aa354(void* p0) { TT* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_005aae1c(void* s, int a, void* b) { TT* t = stub_005aa354(b); E* e = t->at(); if (!e) return 0; u32 o = fn_005afd48(t->x, fn_005b05c8(fn_005b0908(s))); if (o >= fn_005afc08(t->x)) return 0; e->k = 4; e->v = o; return 1; }
}
