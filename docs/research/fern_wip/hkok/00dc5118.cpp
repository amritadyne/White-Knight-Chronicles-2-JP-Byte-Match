extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Hk { T* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} void rs(int k, const T& f) { int o = n; if (k > o) { int c = cap & 0x3fffffff; if (c < k) { int m = c * 2; fn_00c86700(this, k < m ? m : k, sizeof(T)); } for (int i = o; i < k; i++) d[i] = f; } n = k; } };
extern "C" void fn_00c86700(void*, int, int);
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual int n(); };
struct R { V* v; };
struct B0 { u16 size; s16 refs; B0() : refs(1) {} virtual ~B0(); };
struct B1 : B0 { u32 u; B1(void* x) : u((u32)x) {} virtual ~B1(); };
struct T : B1 { Hk<s16> a; T(R* r, int, int, void* x); virtual ~T(); };
T::T(R* r, int, int, void* x) : B1(x) { if (x) { a.rs(r->v->n(), -1); } }
// as ._ZN1TC1EP1RiiPv 00dc5118
