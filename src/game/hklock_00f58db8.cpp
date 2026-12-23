extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f58db8> struct Ar_00f58db8 { T_00f58db8* d; int n; int cap; T_00f58db8& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00f58db8> struct Hk_00f58db8 { T_00f58db8* d; int n; u32 cap; T_00f58db8& operator[](int i) { return d[i]; } void push(const T_00f58db8& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f58db8)); d[n++] = x; } void push2(T_00f58db8 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f58db8)); d[n] = x; n++; } };
template<class T_00f58db8> struct H2_00f58db8 { T_00f58db8* d; int n; u32 cap; void push(const T_00f58db8& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f58db8)); int k = n; d[k] = x; n = k + 1; } void push2(T_00f58db8 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f58db8)); d[n++] = x; } void push3(T_00f58db8 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f58db8)); int k = n; d[k] = x; k++; n = k; } };
struct E_00f58db8 { u32 p; int z[23]; };
struct T_00f58db8 { int z[4]; Ar_00f58db8<E_00f58db8> a; };
extern "C" void fn_00f58db8(T_00f58db8* t, H2_00f58db8<u32>* o) { Ar_00f58db8<E_00f58db8>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) o->push2(a[i].p); }
// as .fn_00f58db8 00f58db8
