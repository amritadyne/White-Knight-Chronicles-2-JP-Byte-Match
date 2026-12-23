extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
struct N { int z; N* nx; void** q; };
extern N* G;
extern "C" { void fn_00c86620(void*, int); void fn_00c9151c(void*); }
struct B { N** d; int n; int cap; B(N** a, int b, int c) : d(a), n(b), cap(c) {} N*& operator[](int i) { return d[i]; } void push(N* x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, 4); d[n++] = x; } ~B() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 4, 24); } };
struct A : B { N* s[128]; A() : B(s, 0, 0x80000080) {} };
extern "C" void fn_00c99a18() { A a; for (N* p = G; p; p = p->nx) a.push(p); for (int i = a.n - 1; i >= 0; i--) { fn_00c9151c(*a[i]->q); *a[i]->q = 0; } }
// as .fn_00c99a18 00c99a18
