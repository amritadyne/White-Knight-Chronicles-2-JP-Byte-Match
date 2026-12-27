#include "wkc2.h"
struct R { char p[28]; void* v; }; struct P { int z; void* r; int y[2]; int k; }; struct B { char p[76]; void* m; }; struct A { int z[2]; B* b; }; struct G { char p[108]; A* a; };
extern G* g_014a54b8; extern "C" R* fn_00bc8960(void*, void*, int); extern "C" { static P* __attribute__((noinline)) stub_00852460(void* p0) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" void* fn_008524f4(void* a) { P* p = stub_00852460(a); void* m = g_014a54b8->a->b->m; if (!p) return 0; if (!p->k) { R* r = fn_00bc8960(m, p->r, 1); if (!r) return 0; return r->v; } return p->r; }
