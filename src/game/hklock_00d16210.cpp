extern "C" void stub_any();
#include "wkc2.h"
template <class T_00d16210> struct Ar_00d16210 { T_00d16210* d; int n; int cap; T_00d16210& operator[](int i) { return d[i]; } };
struct A_00d16210 { int a, b; };
struct B4_00d16210 { int a, b, c, d; };
struct T_00d16210 { Ar_00d16210<A_00d16210> a; Ar_00d16210<B4_00d16210> b; };
static inline void f1(char* p, Ar_00d16210<A_00d16210>& a) { for (int i = 0; i < a.n; i++) *(char**)(p + a[i].a) = p + a[i].b; }
static inline void f2(char* p, Ar_00d16210<B4_00d16210>& a) { for (int i = 0; i < a.n; i++) *(int*)(p + a[i].a) = a[i].b; }
extern "C" void fn_00d16210(T_00d16210* t, char* p) { Ar_00d16210<A_00d16210>& a = t->a; Ar_00d16210<B4_00d16210>& b = t->b; f1(p, a); f2(p, b); }
// as .fn_00d16210 00d16210
