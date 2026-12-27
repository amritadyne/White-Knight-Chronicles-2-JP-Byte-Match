#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
enum R { R0, R1 }; struct E { int v; char p[212]; }; struct T { E* e; }; struct C { u16 n; char p[10]; T* t; E* last() const { return n ? &t->e[n - 1] : 0; } }; struct A { char p[16]; C c; };
extern "C" R fn_0031abc0(A* a, int* o, int k) { if (!o) return R0; E* e = a->c.last(); while (e && k) ; if (e->v) { *o = e->v; return R1; } return R0; }
