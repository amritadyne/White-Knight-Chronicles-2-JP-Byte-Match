#include "wkc2.h"
struct E { short k; char p[10]; }; struct O { char p[8]; char m[56]; u32 n; char q[36]; u32 cap; char r[72]; E* e; }; extern "C" { void* fn_005b0908(void*); void* fn_005b05c8(void*); short fn_005afd3c(void*, void*); } extern "C" static O* __attribute__((noinline,pure)) stub_005aa354(int p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_005aaa00(void* s, int a, int b) { int r = 0; O* o = stub_005aa354(b); u32 n = o->n; if (o->cap > n) { E* e = o->e ? o->e + n : 0; if (e) { e->k = fn_005afd3c(o->m, fn_005b05c8(fn_005b0908(s))); r = 1; } } return r; }
}
