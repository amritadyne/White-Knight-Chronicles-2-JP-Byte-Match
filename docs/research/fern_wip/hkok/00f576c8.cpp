extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T> struct Hk { T* d; int n; u32 cap; T& operator[](int i) { return d[i]; } void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = x; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n] = x; n++; } };
struct E { int v[8]; };
struct R { int z[4]; Hk<E> a; };
struct T { int z[4]; Ar<R*> a; };
struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void go(int, const char*, E*, int, int); };
extern "C" int fn_01057314(int);
extern const char KS[];
extern "C" void fn_00f576c8(T* t, S* s) { Ar<R*>& a = t->a; for (int i = 0; i < a.n; i++) { Hk<E>& b = a[i]->a; int c = b.cap * 32; if ((int)b.cap >= 0) { int m = fn_01057314(c); s->go(3, KS, b.d, b.n * 32, m); } } }
// as .fn_00f576c8 00f576c8
