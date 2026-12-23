extern "C" void stub_any();
#include "wkc2.h"
template <class T_00af4560> struct Ar_00af4560 { T_00af4560* d; int n; int cap; T_00af4560& operator[](int i) { return d[i]; } };
struct N_00af4560 { int t; int z[7]; N_00af4560* c; N_00af4560* nx; int fl; };
struct S_00af4560 { N_00af4560* n; N_00af4560** o; };
extern "C" { static __attribute__((noinline)) void stub_00af4030(void* a, N_00af4560* b, int* c, S_00af4560* d) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c), "r"(d) : "memory"); } }
extern "C" { static __attribute__((noinline)) bool stub_00af3a30(N_00af4560* a) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a) : "memory"); return r; } }
extern "C" void fn_00af4560(void* t, S_00af4560* s) { N_00af4560* n = s->n; int d = 0; if (n->t != 2 || stub_00af3a30(n)) { if (n->fl) { s->o[d++] = n; } else for (N_00af4560* c = n->c; c; c = c->nx) stub_00af4030(t, c, &d, s); } s->o[d] = 0; }
// as .fn_00af4560 00af4560
