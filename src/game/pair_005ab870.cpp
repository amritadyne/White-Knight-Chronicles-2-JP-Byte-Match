#include "wkc2.h"
struct E { char p[16]; int k; }; struct O { char p[8]; char m[60]; u32 n; char q[40]; u32 cap; char r[84]; E* e; }; extern "C" { void* fn_005b0908(void*); void* fn_005b05c8(void*); int fn_005afd48(void*, void*); } extern "C" static O* __attribute__((noinline,pure)) stub_005aa354(int p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_005ab870(void* s, int a, int b) { int r = 0; O* o = stub_005aa354(b); u32 n = o->n; if (o->cap > n) { E* e = o->e ? o->e + n : 0; if (e) { e->k = fn_005afd48(o->m, fn_005b05c8(fn_005b0908(s))); r = 1; } } return r; }
}
