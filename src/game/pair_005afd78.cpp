#include "wkc2.h"
struct E { u8 a, b, c, d; }; struct H { char p[52]; u32 o; }; struct S { u32 b; u32 z; H* h; }; extern "C" static u32 __attribute__((noinline, pure)) stub_005afc20(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u32 __attribute__((noinline)) stub_005afc18(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_005afd78(S* s, u32 x, u32 y, int m) { u32 w = stub_005afc20(s); u32 h = stub_005afc18(s); if (x >= h || y >= w) return 0; E* t = (E*)(s->b + s->h->o); if (!t) return 0; E* e = &t[w * x + y]; u8 r = (e->c & m) != 0; if (e->d == 2) return r; if (e->d == 1) return r ^ 1; return 0; }
}
