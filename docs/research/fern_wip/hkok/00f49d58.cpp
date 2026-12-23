extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" { void fn_010571c4(void*, int, int); void fn_01057194(u32, void*, int, int); }
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
template<class T> struct Hk { T* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} T& operator[](int i) { return d[i]; } void rs(int k) { int c = cap & 0x3fffffff; if (c < k) { int m = c * 2; fn_010571c4(this, k < m ? m : k, sizeof(T)); } n = k; } ~Hk() { if (cap >= 0) fn_01057194(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct Q { float a; Hk<float> b; };
struct T;
struct X;
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(float, T*, X*, Q*); };
struct T { int z[9]; V* v; int y[37]; float a; Hk<float> b; };
extern "C" void fn_00f49d58(T* t, float f, X* x) { Q q; Hk<float>& b = t->b; q.a = t->a; q.b.rs(b.n); for (int i = 0; i < b.n; i++) q.b[i] = b[i]; t->v->go(f, t, x, &q); t->a = q.a; for (int i = 0; i < b.n; i++) b[i] = q.b[i]; }
// as .fn_00f49d58 00f49d58
