extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f576c8> struct Ar_00f576c8 { T_00f576c8* d; int n; int cap; T_00f576c8& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00f576c8> struct Hk_00f576c8 { T_00f576c8* d; int n; u32 cap; T_00f576c8& operator[](int i) { return d[i]; } void push(const T_00f576c8& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f576c8)); d[n++] = x; } void push2(T_00f576c8 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f576c8)); d[n] = x; n++; } };
struct E_00f576c8 { int v[8]; };
struct R_00f576c8 { int z[4]; Hk_00f576c8<E_00f576c8> a; };
struct T_00f576c8 { int z[4]; Ar_00f576c8<R_00f576c8*> a; };
struct S_00f576c8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void go(int, const char*, E_00f576c8*, int, int); };
extern "C" int fn_01057314(int);
extern const char KS[];
extern "C" void fn_00f576c8(T_00f576c8* t, S_00f576c8* s) { Ar_00f576c8<R_00f576c8*>& a = t->a; for (int i = 0; i < a.n; i++) { Hk_00f576c8<E_00f576c8>& b = a[i]->a; int c = b.cap * 32; if ((int)b.cap >= 0) { int m = fn_01057314(c); s->go(3, KS, b.d, b.n * 32, m); } } }
// as .fn_00f576c8 00f576c8
