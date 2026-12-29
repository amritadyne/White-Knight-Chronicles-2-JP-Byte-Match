#include "wkc2.h"
struct S { struct A* k0; }; struct E { u8 a, b; u16 c; };
extern "C" static u16 __attribute__((noinline)) stub_00559934(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" struct B* fn_005a5e48(S*, int);
extern "C" struct C* fn_00562e6c(A*, int);
extern "C" struct D* fn_0055eb2c(C*, u16);
extern "C" int fn_005afe54(B*);
extern "C" E* fn_005b01ec(B*);
extern "C" bool fn_005a2e34(D*, u16, u8);
static inline u8 f(D* d, E* e) { if (!fn_005a2e34(d, e->c, e->b)) return 0; return 1 << e->a; } extern "C" u8 fn_00559b6c(S* s) { B* b = fn_005a5e48(s, 0); if (!b) return 0; C* x = fn_00562e6c(s->k0, 0); D* d = fn_0055eb2c(x, stub_00559934(s)); if (!d) return 0; int n = fn_005afe54(b); E* e = fn_005b01ec(b); u32 r = 0; for (int i = 0; i != n; i++, e++) { r |= f(d, e); } return r; }
