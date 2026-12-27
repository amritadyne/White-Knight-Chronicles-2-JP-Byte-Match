extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f49d58> struct Ar_00f49d58 { T_00f49d58* d; int n; int cap; T_00f49d58& operator[](int i) { return d[i]; } };
extern "C" { void fn_010571c4(void*, int, int); void fn_01057194(u32, void*, int, int); }
struct Mm_00f49d58 { u32 f_0; };
extern __thread Mm_00f49d58 tls_00bdd1b0_0;
template<class T_00f49d58> struct Hk_00f49d58 { T_00f49d58* d; int n; int cap; Hk_00f49d58() : d(0), n(0), cap(0x80000000) {} T_00f49d58& operator[](int i) { return d[i]; } void rs(int k) { int c = cap & 0x3fffffff; if (c < k) { int m = c * 2; fn_010571c4(this, k < m ? m : k, sizeof(T_00f49d58)); } n = k; } ~Hk_00f49d58() { if (cap >= 0) fn_01057194(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00f49d58), 24); } };
struct Q_00f49d58 { float a; Hk_00f49d58<float> b; };
struct T_00f49d58;
struct X_00f49d58;
struct V_00f49d58 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(float, T_00f49d58*, X_00f49d58*, Q_00f49d58*); };
struct T_00f49d58 { int z[9]; V_00f49d58* v; int y[37]; float a; Hk_00f49d58<float> b; };
extern "C" void fn_00f49d58(T_00f49d58* t, float f, X_00f49d58* x) { Q_00f49d58 q; Hk_00f49d58<float>& b = t->b; q.a = t->a; q.b.rs(b.n); for (int i = 0; i < b.n; i++) q.b[i] = b[i]; t->v->go(f, t, x, &q); t->a = q.a; for (int i = 0; i < b.n; i++) b[i] = q.b[i]; }
// as .fn_00f49d58 00f49d58
