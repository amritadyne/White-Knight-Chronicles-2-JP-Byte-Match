#include "wkc2.h"
#include "wkc2.h"
struct T { u8 k; char z[21]; s16 a, b, c; }; extern "C" float fn_005a2b20(float);
extern "C" { static u32 __attribute__((noinline)) stub_0059a0f4(T** p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_0059d03c(T** s, int v) { u32 k = stub_0059a0f4(s); T* t = *s; if (t->k == 0) { switch (k) { case 0x30ca9bd9: return (int)((float)v * fn_005a2b20(t->b)); case 0x9201b85c: return (int)((float)v * fn_005a2b20(t->a)) + t->b; case 0x092a3b7a: return (int)((float)v * fn_005a2b20(t->b)) + t->c; } } return 0; }
