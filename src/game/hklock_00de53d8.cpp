extern "C" void stub_any();
#include "wkc2.h"
template <class T_00de53d8> struct Ar_00de53d8 { T_00de53d8* d; int n; int cap; T_00de53d8& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00de53d8> struct Hk_00de53d8 { T_00de53d8* d; int n; u32 cap; T_00de53d8& operator[](int i) { return d[i]; } void push(const T_00de53d8& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00de53d8)); d[n++] = x; } void push2(T_00de53d8 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00de53d8)); d[n] = x; n++; } };
struct T_00de53d8 { int z[17]; Hk_00de53d8<u32> a; };
struct S_00de53d8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void a4(int, u32, int); virtual void a5(); virtual void go(int, const char*, u32*, int, int); };
extern "C" int fn_00cd9adc(int); extern "C" void fn_00c91590(T_00de53d8*, S_00de53d8*, const char*);
extern const char KS[]; extern const char KT[];
extern "C" void fn_00de53d8(T_00de53d8* t, S_00de53d8* s) { Hk_00de53d8<u32>& a = t->a; int c = a.cap * 4; if ((int)a.cap >= 0) { int m = fn_00cd9adc(c); s->go(3, KS, a.d, a.n * 4, m); } for (int i = 0; i < a.n; i++) s->a4(0, a[i], 0); fn_00c91590(t, s, KT); }
// as .fn_00de53d8 00de53d8
