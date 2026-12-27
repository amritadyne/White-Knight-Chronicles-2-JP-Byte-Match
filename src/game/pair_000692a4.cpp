#include "wkc2.h"
#include "wkc2.h"
struct K { char z[16]; void** p; int n; bool on; }; struct S { char z[180]; u16 c; };
extern "C" { static K** __attribute__((noinline)) stub_0006913c(S* p0, int p1) { K** r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void* fn_000692a4(S* s, void** a, int* b, int k, int lk) { K** p = stub_0006913c(s, k); if (!p) return 0; K* e = *p; int x_0 = e->on; if (!x_0 && lk) { e->on = 1; s->c++; } if (a) *a = *e->p; if (b != 0) *b = e->n; return *e->p;}
