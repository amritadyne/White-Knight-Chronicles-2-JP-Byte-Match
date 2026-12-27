#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { static u8 __attribute__((noinline)) stub_000a6ed0(void* p0, void* p1, void* p2, void* p3, void* p4, void* p5, void* p6, void* p7) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6), "r"(p7)); return r; } } struct V { vf4 v; V() {} V(const vf4& a) : v(a) {} };
extern "C" u8 fn_000a7434(const vf4* a, const vf4* b, void* c, void* d, void* e, void* g) { vf4 y, x; x = *a; y = *b; vf4 v, u; return stub_000a6ed0(&x, &y, c, &v, &u, d, e, g); }
