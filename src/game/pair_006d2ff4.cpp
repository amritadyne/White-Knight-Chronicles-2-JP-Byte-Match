#include "wkc2.h"
#include "wkc2.h"
struct B { char p[404]; u32 o; }; struct A { char p[67360]; u32 k, k2; s16 pad, x, y; }; extern "C" { int fn_00048e64(B*, int, u32); void fn_0004daa4(B*, u32, u32, s16*, s16*); void fn_0004e4d4(B*, u32, u32, s16, s16); void fn_0004dfc8(B*, u32, u32, int, bool); }
extern "C" void fn_006d2ff4(A* a, B* b, int c) { u32 o = b->o; fn_0004daa4(b, o, c + a->k2, &a->x, &a->y); a->x -= 40; a->y -= 24; fn_0004e4d4(b, o, a->k, a->x, a->y); for (s64 i = 0; i < 12; i++) { int t = i; fn_0004dfc8(b, o, fn_00048e64(b, 1583, 200) + t, 1, c == t); } }
