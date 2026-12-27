#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { int a; u32 u; u8 c, d; char zz[2]; }; struct A { char p[4868]; E* e; u16 n; };
extern "C" E* fn_007e58e8(A* a, u8 x, u8 y, u32 z) { for (u16 i = 0; i < a->n; i++) { E* e = &a->e[i]; if (e->d == x && e->c == y && e->u == z) return e; } return 0; }
