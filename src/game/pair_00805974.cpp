#include "wkc2.h"
struct E { s16 h0, h2; char p[52]; s16 m[4]; char q[8]; u8 on; char r[3]; }; extern "C" void fn_00046278(E*); struct W; struct S { char p[11044]; E e[4]; char r[64]; W* w; }; extern "C" u32 fn_00802ca0(W*, int); extern "C" static void __attribute__((noinline)) stub_00804ac8(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_00805974(S* s) { for (int i = 0; i < 4; i++) { fn_00046278(&s->e[i]); s->e[i].on = 1; s->e[i].m[0] = 1; s->e[i].m[1] = 1; s->e[i].m[2] = 1; s->e[i].m[3] = 1; } stub_00804ac8(s, fn_00802ca0(s->w, 0)); return 0; }
