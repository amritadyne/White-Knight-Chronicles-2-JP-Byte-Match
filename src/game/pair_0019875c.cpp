#include "wkc2.h"
#include "wkc2_vmath.h"
struct A; struct E; extern "C" { void fn_00081f38(A*); u32 fn_00082624(A*); void fn_00081f40(E*, u32); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { char c[140]; }; struct Rl { E* e; int n; void fix(u32 b) { if (e == (E*)-1) e = 0; else e = (E*)((char*)e + b); } }; struct A { char p[8]; Rl r; };
extern "C" void fn_0019875c(A* a) { u32 b = fn_00082624(a); a->r.fix(b); Rl* r = &a->r; int n = r->n; for (E* e = r->e; n != 0; n--) { fn_00081f40(e, b); e++; } fn_00081f38(a); }
