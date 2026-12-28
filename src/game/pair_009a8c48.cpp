#include "wkc2.h"
struct O { u32 z; int k; }; struct L1 { O* o; L1* n; short c; }; struct S { char p[4272]; L1* l; u32 z[3]; int cnt; }; extern "C" static bool __attribute__((noinline)) stub_009a8a84(S* p0, L1* p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_009a8c48(S* s, int k) { if (!k) return 0; L1* e = s->l; L1* p = 0;while (e) { L1* n = e->n; O* o = e->o;if (o && o->k == k) { e->c--; if (e->c <= 0) e->c = 0; if (!stub_009a8a84(s, e)) return 0; if (p) p->n = n; else s->l = n;s->cnt--; return 1; } p = e; e = n;} return 0; }
}
