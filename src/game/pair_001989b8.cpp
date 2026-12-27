#include "wkc2.h"
#include "wkc2_vmath.h"
struct A; struct E; extern "C" { void fn_00081f34(A*); u32 fn_00082624(A*); void fn_00081f3c(E*, u32); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { char c[160]; }; struct Rl { E* e; int n; void un(u32 b) { if (b && e && e != (E*)-1) (u32&)e -= b; else e = (E*)-1; } static E* rel(E* p, u32 b) { if (b && p && p != (E*)-1) return (E*)((u32)p - b); return (E*)-1; } }; struct A { char p[40]; Rl r; };
extern "C" void fn_001989b8(A* a) { fn_00081f34(a); u32 b = fn_00082624(a); Rl* r = &a->r; E* e = r->e; int n = r->n; while (n) { fn_00081f3c(e, b); n--; e++; } r->un(b); }
