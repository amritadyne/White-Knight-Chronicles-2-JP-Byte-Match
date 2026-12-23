extern "C" void stub_any();
#include "wkc2.h"
template <class T_00c99a18> struct Ar_00c99a18 { T_00c99a18* d; int n; int cap; T_00c99a18& operator[](int i) { return d[i]; } };
struct Mm_00c99a18 { u32 f_0; };
extern __thread Mm_00c99a18 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
struct N_00c99a18 { int z; N_00c99a18* nx; void** q; };
extern N_00c99a18* G;
extern "C" { void fn_00c86620(void*, int); void fn_00c9151c(void*); }
struct B_00c99a18 { N_00c99a18** d; int n; int cap; B_00c99a18(N_00c99a18** a, int b, int c) : d(a), n(b), cap(c) {} N_00c99a18*& operator[](int i) { return d[i]; } void push(N_00c99a18* x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, 4); d[n++] = x; } ~B_00c99a18() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 4, 24); } };
struct A_00c99a18 : B_00c99a18 { N_00c99a18* s[128]; A_00c99a18() : B_00c99a18(s, 0, 0x80000080) {} };
extern "C" void fn_00c99a18() { A_00c99a18 a; for (N_00c99a18* p = G; p; p = p->nx) a.push(p); for (int i = a.n - 1; i >= 0; i--) { fn_00c9151c(*a[i]->q); *a[i]->q = 0; } }
// as .fn_00c99a18 00c99a18
