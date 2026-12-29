#include "wkc2.h"
struct SH { u32 h[5]; u32 k20; u32 k24; u32 ix; u8 b[64]; int done; int bad; };
extern "C" static void __attribute__((noinline)) stub_00089b70(SH* p0) { __asm__ volatile ("" : : "r"(p0)); }
inline void pad(SH* c) { if (c->ix > 55) { c->b[(int)c->ix++] = 0x80; while (c->ix < 64) c->b[(int)c->ix++] = 0; stub_00089b70(c); while (c->ix < 56) c->b[(int)c->ix++] = 0; } else { c->b[(int)c->ix++] = 0x80; while (c->ix < 56) c->b[(int)c->ix++] = 0; } c->b[56] = c->k24 >> 24; c->b[57] = c->k24 >> 16; c->b[58] = c->k24 >> 8; c->b[59] = c->k24; c->b[60] = c->k20 >> 24; c->b[61] = c->k20 >> 16; c->b[62] = c->k20 >> 8; c->b[63] = c->k20; stub_00089b70(c); }
extern "C" int fn_00089fa8(SH* c, u8* o) { int i; if (!c || !o) return 1; if (c->bad) return c->bad; if (!c->done) { pad(c); for (i = 0; i < 64; i++) c->b[i] = 0; c->k20 = 0; c->k24 = 0; c->done = 1; } for (i = 0; i < 20; i++) o[i] = c->h[i >> 2] >> 8 * (3 - (i & 3)); return 0; }
