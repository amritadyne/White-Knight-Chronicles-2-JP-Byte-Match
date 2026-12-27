extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e6b4d0> struct Ar_00e6b4d0 { T_00e6b4d0* d; int n; int cap; T_00e6b4d0& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00e6b4d0> struct Hk_00e6b4d0 { T_00e6b4d0* d; int n; u32 cap; T_00e6b4d0& operator[](int i) { return d[i]; } void push(const T_00e6b4d0& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00e6b4d0)); d[n++] = x; } void push2(T_00e6b4d0 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00e6b4d0)); d[n] = x; n++; } };
struct E8_00e6b4d0 { u32 p; int z; };
struct T_00e6b4d0 { int z[84]; Hk_00e6b4d0<E8_00e6b4d0> a; };
struct S_00e6b4d0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void a4(int, u32, int); virtual void a5(); virtual void go(int, const char*, E8_00e6b4d0*, int, int); virtual void beg(const char*); virtual void end(); };
extern "C" int fn_00cd9adc(int); extern "C" void fn_00e01910(T_00e6b4d0*, S_00e6b4d0*, const char*);
extern const char KS[]; extern const char KT[]; extern const char KU[];
extern "C" void fn_00e6b4d0(T_00e6b4d0* t, S_00e6b4d0* s) { fn_00e01910(t, s, KT); Hk_00e6b4d0<E8_00e6b4d0>& a = t->a; int c = a.cap * 8; if ((int)a.cap >= 0) { int m = fn_00cd9adc(c); s->go(3, KS, a.d, a.n * 8, m); } s->beg(KU); for (int i = 0; i < a.n; i++) s->a4(0, a[i].p, 0); s->end(); }
// as .fn_00e6b4d0 00e6b4d0
