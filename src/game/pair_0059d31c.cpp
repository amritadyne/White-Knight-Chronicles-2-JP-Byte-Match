#include "wkc2.h"
#include "wkc2.h"
struct T { u8 k; char z[21]; s16 a, b, c; }; struct S { T* t; }; extern "C" float fn_005a2b20(float);
extern "C" { static u32 __attribute__((noinline)) stub_0059a0f4(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_0059d31c(S* s, int k) { u32 h = stub_0059a0f4(s); T* t = s->t; if (t->k) return 0; switch (h) { case 0x0E47FF63: return (int)((float)k * fn_005a2b20(t->b)) + t->c; case 0x0B08E9E6: return (int)((float)k * fn_005a2b20(t->a)) + t->b; case 0x30CA9BD9: return (int)((float)k * fn_005a2b20(t->c)); } return 0; }
