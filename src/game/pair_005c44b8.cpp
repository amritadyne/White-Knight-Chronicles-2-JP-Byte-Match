#include "wkc2.h"
struct E { char p[16]; int nx; }; struct Ls { E e[64]; int h; u32 z; int n; E* first() { if (h < 0 || !n) return 0; return &e[h]; } E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; } };  struct S { char p[1292]; Ls l; }; struct O { u32 a, b; }; extern "C" static void __attribute__((noinline)) stub_005c4038(O* p0, E* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
u32 fn_005c44b8(S* s, int, O* o, u32 n) { Ls* l = &s->l; u32 i = 0; for (E* p = l->first(); p; p = l->nx(p)) { if (i >= n) break; stub_005c4038(&o[i], p); i++; } return i; }
}
