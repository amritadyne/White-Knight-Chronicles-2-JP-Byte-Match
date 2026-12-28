#include "wkc2.h"
enum ZE1_ { ZE1__a = 0, ZE1__b = 255 } __attribute__((packed));

enum ZE0_ { ZE0__a = 0, ZE0__b = 255 } __attribute__((packed));

extern "C" struct Q { char p[404]; u32 k; }; struct S { char p0[39664]; u32 a; char p1[244]; ZE0_ b; char p2[25]; ZE1_ r; char p3[325]; u8 c; }; extern "C" { void fn_0004dfc8(void*, u32, u32, int, int); int fn_006f8b4c(S* s, int, int, Q* q) { u32 k = q->k; if (s->b && s->c) { fn_0004dfc8(q, k, s->a, 1, 0); goto end; } end: s->r = (ZE1_)(1); return 1; } }
