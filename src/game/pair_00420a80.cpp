#include "wkc2.h"
enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

extern "C" struct Q { int st; u32 v; u32 a; int b; }; struct S { u32 z[2]; u32 a; ZE0_ b; u32 c; }; extern "C" { bool fn_00420a80(S* s, int k) { Q q[2] = {{0}}; q[0].st = 1; q[0].v = s->a; q[0].a = s->b; q[0].b = (ZE0_)(s->c); Q* e = q; while (e->st && e->st != k) e++; if (!e->v || !e->a) return false; bool r = e->b == 0; return !r; } }
