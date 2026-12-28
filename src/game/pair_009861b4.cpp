#include "wkc2.h"
extern "C" { void fn_009a6a98(void*, void*); void fn_009a5828(void*); void fn_009a5810(void*); } struct H { u32 a, b, c; ~H() { fn_009a5828(this); }  }; struct O { char p[1296]; H h; }; struct M { O* o; }; struct A { char p[4]; }; struct S { char p[25120]; A a; }; extern "C" static void __attribute__((noinline)) stub_00986104(S* p0, M* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" static inline void add(A* a, S* s, M* m) { if (!a) return; stub_00986104(s, m); if (m) { O* o = m->o; if (o) { { H h(o->h); fn_009a6a98(a, &h); } fn_009a5810(&o->h); } } } void fn_009861b4(S* s, M* m) { add(&s->a, s, m); }
}
