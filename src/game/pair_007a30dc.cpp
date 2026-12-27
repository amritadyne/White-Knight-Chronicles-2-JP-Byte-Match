#include "wkc2.h"

#include "wkc2_vmath.h"
extern "C" { struct B; int fn_00048e64(B*, int, u32); void fn_0004e14c(B*, void*, u32, int, s16*, s16*); void fn_0004e4d4(B*, void*, u32, s16, s16); void fn_0004dfc8(B*, void*, u32, int, bool); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct B { char p[404]; void* o; }; struct A { char p[1004]; u32 k; char q[112434]; s16 x, y; char r[91634]; u32 m; };
extern "C" void fn_007a30dc(A* a, B* b, u16 c) { void* o = b->o; int t = fn_00048e64(b, 985, a->m); fn_0004e14c(b, o, t + c, 0, &a->x, &a->y); a->x -= 40; a->y -= 24; fn_0004e4d4(b, o, a->k, a->x, a->y); for (u32 i = 0; i < 2; i++) { int j = i; int t = fn_00048e64(b, 985, a->m); fn_0004dfc8(b, o, t + j, 1, c == i); } }

