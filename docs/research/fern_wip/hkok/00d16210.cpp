extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct A { int a, b; };
struct B4 { int a, b, c, d; };
struct T { Ar<A> a; Ar<B4> b; };
static inline void f1(char* p, Ar<A>& a) { for (int i = 0; i < a.n; i++) *(char**)(p + a[i].a) = p + a[i].b; }
static inline void f2(char* p, Ar<B4>& a) { for (int i = 0; i < a.n; i++) *(int*)(p + a[i].a) = a[i].b; }
extern "C" void fn_00d16210(T* t, char* p) { Ar<A>& a = t->a; Ar<B4>& b = t->b; f1(p, a); f2(p, b); }
// as .fn_00d16210 00d16210
