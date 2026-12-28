#include "wkc2.h"
struct PI { void* p; operator u32() const { return (u32)p; } void operator=(u32 x) { p = (void*)x; } };
struct O { u32 z; int k; char p[11]; u8 on; struct { u32 a, b; }* h; char q[44]; u8 b; bool is(int n) { return k == n; } bool ok() { return b && (is(5) || is(6)); } }; struct E { O* o; u32 z[2]; int nx; }; struct Ls { E e[256]; int h; u32 z; PI n; E* first() { if (h < 0 || !n) return 0; return &e[h]; } E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; } }; struct S { char p[31992]; Ls l; }; extern "C" static void __attribute__((noinline)) stub_005791e8(void* p0, O* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_00579418(S* s, void* a, u32 n) { Ls* l = &s->l; for (E* p = (E*)l->first(); p; p = (E*)l->nx(p)) { O* o = p->o; if (o->ok() && o->on && o->h->b <= n) stub_005791e8(a, o); } }
}
