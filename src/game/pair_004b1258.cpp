#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { u32 id; char p[24]; bool f; }; struct A { int a; E* e; int b; u32 n; };
extern "C" int fn_004b1258(A* a, u32 id) { E* e = a->e; if (!e) return -2; for (u32 i = 0; i < a->n; i++) if (e[i].id == id) { e[i].f = false; return 0; } return -1; }
