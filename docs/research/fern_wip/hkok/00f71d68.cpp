extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct E { s16 k; s16 z[31]; };
struct T { int z[2]; Ar<E> a; };
extern "C" E* fn_00f71d68(int k, T* t) { Ar<E>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { E* e = &a[i]; if (e->k == (s16)k) return e; } return 0; }
// as .fn_00f71d68 00f71d68
