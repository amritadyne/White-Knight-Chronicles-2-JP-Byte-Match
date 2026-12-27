#include "wkc2.h"
#include "wkc2.h"
struct E { char z[16]; }; struct S { char z[8]; u32 n; E* p; };
extern "C" { static u8 __attribute__((noinline)) stub_0043ecf8(S* p0, E* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" E* fn_0043ef14(S* s, u16 k) { E* p = s->p; if (!p) return 0; if (!s->n) return 0; u16 c = 0; for (u32 i = 0; i < s->n; i++, p++) if (stub_0043ecf8(s, p)) { if (k == c) return p; c++; } return 0; }
