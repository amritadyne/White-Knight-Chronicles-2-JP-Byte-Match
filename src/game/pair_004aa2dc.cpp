#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_004a9e90(void* a0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
struct E { char z[20]; }; struct S { char z[20]; u32 n; E* p; };
extern "C" E* fn_004aa2dc(S* s, u16 k, int m) { if (s->n == 0) return 0; if (s->n <= k) return 0; if (m == 0) return &s->p[k]; E* p = s->p; u16 c = 0; for (u32 i = 0; i < s->n; i++, p++) if (stub_004a9e90(p)) { if (k == c) return p; c++; } return 0; }
