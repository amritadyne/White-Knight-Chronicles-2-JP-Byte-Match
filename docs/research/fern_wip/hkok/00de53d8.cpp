extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T> struct Hk { T* d; int n; u32 cap; T& operator[](int i) { return d[i]; } void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = x; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n] = x; n++; } };
struct T { int z[17]; Hk<u32> a; };
struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void a4(int, u32, int); virtual void a5(); virtual void go(int, const char*, u32*, int, int); };
extern "C" int fn_00cd9adc(int); extern "C" void fn_00c91590(T*, S*, const char*);
extern const char KS[]; extern const char KT[];
extern "C" void fn_00de53d8(T* t, S* s) { Hk<u32>& a = t->a; int c = a.cap * 4; if ((int)a.cap >= 0) { int m = fn_00cd9adc(c); s->go(3, KS, a.d, a.n * 4, m); } for (int i = 0; i < a.n; i++) s->a4(0, a[i], 0); fn_00c91590(t, s, KT); }
// as .fn_00de53d8 00de53d8
