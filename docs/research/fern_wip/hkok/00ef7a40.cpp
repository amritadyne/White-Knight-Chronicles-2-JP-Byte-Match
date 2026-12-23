extern "C" void stub_any();
#include "wkc2.h"
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct Wl;
struct L1 { virtual ~L1() {} virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); };
struct L2 { virtual ~L2() {} };
struct Lk { int z[4]; };
extern "C" { void fn_00df3ff4(void*, L1*); void fn_00e017d0(void*, L2*); Lk fn_00e2004c(Wl*, int); }
struct B0 { virtual ~B0() {} };
struct RO : B0 { virtual void b0(); virtual void b1(); virtual void b2(); virtual void b3(); virtual void b4(); virtual void b5(); u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 52); } };
struct V48 { int z[12]; };
struct T : RO, L1, L2 { int y[8]; Wl* w; int x[16]; Hk<V48> a; Hk<int> b; Hk<void*> p, q; virtual ~T(); };
T::~T() { Hk<void*>& c = p; for (int i = 0; i < c.n; i++) fn_00df3ff4(c[i], this); c.n = 0; Hk<void*>& d = q; for (int i = 0; i < d.n; i++) fn_00e017d0(d[i], this); d.n = 0; fn_00e2004c(w, 0x1300); fn_00c922e8(w); }
// as ._ZN1TD0Ev 00ef7a40
