#include "wkc2.h"
#include "wkc2.h"
extern "C" { void* fn_00031c3c(const char*, u32, u32, u32); void* fn_00bc2ee0(void*, void*, u32); }
struct H { int a; u32 o, n, z; }; struct A { char p[1032]; u32 b; int q; H* h; int r; char* s; void* c; };
extern "C" void* fn_0003939c(A* a, const char* k, u32* o) { void* r = 0; if (k && a->s && *a->s) { H* h = a->h; u32 n = h->n; u32 b0 = a->b, b1 = h->o; *o = n; r = fn_00031c3c(k, *o, 16, 0); a->c = r; if (r) fn_00bc2ee0(r, (void*)(b0 + b1), *o); else *o = 0; r = a->c; } return r; }
