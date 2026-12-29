#include "wkc2.h"
struct SH { u32 h[5]; u32 k20; u32 k24; int ix; u8 b[64]; int done; int bad; };
extern "C" static void __attribute__((noinline)) stub_00089b70(SH* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_00089e50(SH* c, const u8* a, u32 n) { if (!n) return 0; if (!c || !a) return 1; if (c->done) { c->bad = 3; return 3; } if (c->bad) return c->bad; while (n-- && !c->bad) { c->b[c->ix++] = *a & 0xff; c->k20 += 8; if (c->k20 == 0) { c->k24++; if (c->k24 == 0) c->bad = 1; } if (c->ix == 64) stub_00089b70(c); a++; } return 0; }
