extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T> struct Hk { T* d; int n; u32 cap; T& operator[](int i) { return d[i]; } void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = x; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n] = x; n++; } };
template<class T> struct H2 { T* d; int n; u32 cap; void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); int k = n; d[k] = x; n = k + 1; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = x; } void push3(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); int k = n; d[k] = x; k++; n = k; } };
struct E { u32 p; int z[23]; };
struct T { int z[4]; Ar<E> a; };
extern "C" void fn_00f58db8(T* t, H2<u32>* o) { Ar<E>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) o->push2(a[i].p); }
// as .fn_00f58db8 00f58db8
