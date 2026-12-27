#include "wkc2.h"
struct B { u32 a, b, c, d, e; }; struct K { char p[21216]; int o; }; struct M { char p[578800]; u32 lo, hi; char q[856012 - 578808]; K* k; void* w() { return k ? &k->o : 0; } }; extern "C" u32 fn_000f53a0(void*); extern "C" { static B* __attribute__((noinline)) stub_000f9420(void* p0, int p1) { B* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" u32 fn_00105864(M* s) { B* b = stub_000f9420(s, 10); if (b) { if (b->c) { u32 r = fn_000f53a0(s->w()); if (r < s->hi) return s->hi - r; return 0; } return s->lo; } return 0; }
