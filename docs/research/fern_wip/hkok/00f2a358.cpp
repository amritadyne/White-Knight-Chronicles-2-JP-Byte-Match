extern "C" void stub_any();
#include "wkc2.h"
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct E { int a, b; void* p; void rm() { if (p) fn_00c922e8(p); } };
struct RC { void* p; ~RC() { if (p) fn_00c922e8(p); } };
struct F8 { int a, b; };
struct B0 { virtual ~B0() {} };
struct B : B0 { u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((B*)p)->size, 44); } };
struct T : B { Hk<E> a; Hk<F8> c; Hk<void*> b; virtual ~T(); };
T::~T() { T* t = this; Hk<E>& x = a; for (int i = 0; i < x.n; i++) if (x[i].p) fn_00c922e8(x[i].p); Hk<void*>& y = t->b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]); }
// as ._ZN1TD0Ev 00f2a358
