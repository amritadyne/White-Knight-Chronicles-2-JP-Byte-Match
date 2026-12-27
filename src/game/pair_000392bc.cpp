#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" void* fn_00033788(const char*, u32, u32, u32);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct H { int a; u32 o, n, z; }; struct A { char p[1032]; u32 b; int q; H* h; int r; char* s; void* c; };
extern "C" void* fn_000392bc(A* a, const char* k, u32* o) { if (!k || !a->s || !*a->s) return 0; H* h = a->h; const u32& n = h->n; u32 b = a->b + h->o; *o = n; a->c = fn_00033788(k, b, *o, h->z); if (!a->c) *o = 0; return a->c; }
