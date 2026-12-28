#include "wkc2.h"
struct Tt { u8 on; char p[21]; short a, b, c; }; struct S { Tt* t; }; extern "C" float fn_005a2b20(float); extern "C" static u32 __attribute__((noinline)) stub_0059a0f4(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_0059cdcc(S* s, int a) { u32 id = stub_0059a0f4(s); Tt* t = s->t; if (!t->on) { switch (id) { case 0x7e2d0becu: return (int)((float)a * fn_005a2b20((float)t->b)) + t->c; case 0xe50688cau: return (int)((float)a * fn_005a2b20((float)t->a)) + t->b; case 0x30ca9bd9u: return (int)((float)a * fn_005a2b20((float)t->c)); } } return 0; }
}
