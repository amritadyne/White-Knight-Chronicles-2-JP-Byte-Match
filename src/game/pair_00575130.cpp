#include "wkc2.h"
struct M { u32 a, b, c, d; }; struct E { char p[104]; u32 k[3]; char q[172]; M m[10]; u32 y[2]; }; struct It { u32 a, b; E e; }; struct TB { char p[29648]; It t[4]; }; struct S { TB* b; }; extern "C" static bool __attribute__((noinline)) stub_00575070(S* p0, u32 p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_00572c3c(E* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_00bc2fd0(const void*, const void*, u32);
extern "C" {
extern "C" int fn_00575130(S* s, u32 i) { S* qs_ = s; u32 qi_ = i; if (stub_00575070(qs_, qi_)) return 0; E l; stub_00572c3c(&l); It* t = &qs_->b->t[qi_]; E* e = &t->e; if (!fn_00bc2fd0(l.k, e->k, 12)) return 0; for (int j = 0; j < 11; j++) if (l.m[j].a == e->m[j].a) return 0; return 1; }
}
