#include "wkc2.h"
#include "wkc2.h"
struct E { bool z[36]; u16 h; char z1[26]; }; struct S { S() {} char z[28]; E* e; u32 n; };
extern "C" { static u8 __attribute__((noinline)) stub_000bf048(S* p0, int p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_000bf0cc(S* s) { E* e = s->e; if (!e) return 0; u32 r = 0; for (u32 i = 0; i < s->n; i++, e++) { if (!e) continue; u32 k = stub_000bf048(s, e->h); if (r < k) r = k; } return r; }
