#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_0059a0f4(void* a0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" struct P { u8 a; char z[21]; s16 h1, h; }; struct S { P* p; }; extern "C" float fn_005a2b20(float); extern "C" float fn_005a078c(S* s) { P* p = s->p; if (p->a) return 0.0f; switch (stub_0059a0f4(s)) { case 0xc59975ed: return fn_005a2b20(p->h1); case 0xcfe9b13e: case 0xe4a08e38: case 0x0aaeef14: return fn_005a2b20(p->h); } return 0.0f; }
