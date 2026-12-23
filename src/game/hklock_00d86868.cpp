extern "C" void stub_any();
#include "wkc2.h"
template <class T_00d86868> struct Ar_00d86868 { T_00d86868* d; int n; int cap; T_00d86868& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00d86868> struct Hk_00d86868 { T_00d86868* d; int n; u32 cap; T_00d86868& operator[](int i) { return d[i]; } void push(const T_00d86868& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00d86868)); d[n++] = x; } void push2(T_00d86868 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00d86868)); d[n] = x; n++; } };
struct E4_00d86868 { u32 p; int z[3]; };
struct T_00d86868 { int z[6]; Hk_00d86868<E4_00d86868> a; };
struct S_00d86868 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void a4(const char*, u32, int); virtual void a5(); virtual void go(int, const char*, E4_00d86868*, int, int); };
extern "C" int fn_00cd9adc(int); extern "C" void fn_00d80ec4(T_00d86868*, S_00d86868*, const char*);
extern const char KS[]; extern const char KT[]; extern const char KU[];
extern "C" void fn_00d86868(T_00d86868* t, S_00d86868* s) { Hk_00d86868<E4_00d86868>& a = t->a; int c = a.cap * 16; if ((int)a.cap >= 0) { int m = fn_00cd9adc(c); s->go(3, KS, a.d, a.n * 16, m); } for (int i = 0; i < a.n; i++) s->a4(KU, a[i].p, 0); fn_00d80ec4(t, s, KT); }
// as .fn_00d86868 00d86868
