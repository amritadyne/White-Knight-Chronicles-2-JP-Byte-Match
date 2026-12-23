extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct O { int z[11]; void* w; };
struct E { O* o; int z[23]; };
struct T { int z[3]; void* w; Ar<E> a; void f(void* p); };
void T::f(void* p) { w = p; Ar<E>& r = a; int n = r.n; for (int i = 0; i < n; i++) { O* o = r[i].o; if (o) o->w = p; } }
// as ._ZN1T1fEPv 00f591a8
