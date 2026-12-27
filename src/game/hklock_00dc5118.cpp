extern "C" void stub_any();
#include "wkc2.h"
template <class T_00dc5118> struct Hk_00dc5118 { T_00dc5118* d; int n; int cap; Hk_00dc5118() : d(0), n(0), cap(0x80000000) {} void rs(int k, const T_00dc5118& f) { int o = n; if (k > o) { int c = cap & 0x3fffffff; if (c < k) { int m = c * 2; fn_00c86700(this, k < m ? m : k, sizeof(T_00dc5118)); } for (int i = o; i < k; i++) d[i] = f; } n = k; } };
extern "C" void fn_00c86700(void*, int, int);
struct V_00dc5118 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual int n(); };
struct R_00dc5118 { V_00dc5118* v; };
struct B0_00dc5118 { u16 size; s16 refs; B0_00dc5118() : refs(1) {} virtual ~B0_00dc5118(); };
struct B1_00dc5118 : B0_00dc5118 { u32 u; B1_00dc5118(void* x) : u((u32)x) {} virtual ~B1_00dc5118(); };
struct T_00dc5118 : B1_00dc5118 { Hk_00dc5118<s16> a; T_00dc5118(R_00dc5118* r, int, int, void* x); virtual ~T_00dc5118(); };
T_00dc5118::T_00dc5118(R_00dc5118* r, int, int, void* x) : B1_00dc5118(x) { if (x) { a.rs(r->v->n(), -1); } }
// as ._ZN10T_00dc5118C1EP10R_00dc5118iiPv 00dc5118
