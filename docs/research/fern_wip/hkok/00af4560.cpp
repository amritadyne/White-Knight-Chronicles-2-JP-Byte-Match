extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct N { int t; int z[7]; N* c; N* nx; int fl; };
struct S { N* n; N** o; };
extern "C" { static __attribute__((noinline)) void stub_00af4030(void* a, N* b, int* c, S* d) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c), "r"(d) : "memory"); } }
extern "C" { static __attribute__((noinline)) bool stub_00af3a30(N* a) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a) : "memory"); return r; } }
extern "C" void fn_00af4560(void* t, S* s) { N* n = s->n; int d = 0; if (n->t != 2 || stub_00af3a30(n)) { if (n->fl) { s->o[d++] = n; } else for (N* c = n->c; c; c = c->nx) stub_00af4030(t, c, &d, s); } s->o[d] = 0; }
// as .fn_00af4560 00af4560
