extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00ef7a40 { u32 f_0; };
extern __thread Mm_00ef7a40 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00ef7a40> struct Hk_00ef7a40 { T_00ef7a40* d; int n; int cap; T_00ef7a40& operator[](int i) { return d[i]; } ~Hk_00ef7a40() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ef7a40), 24); } };
struct Wl_00ef7a40;
struct L1_00ef7a40 { virtual ~L1_00ef7a40() {} virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); };
struct L2_00ef7a40 { virtual ~L2_00ef7a40() {} };
struct Lk_00ef7a40 { int z[4]; };
extern "C" { void fn_00df3ff4(void*, L1_00ef7a40*); void fn_00e017d0(void*, L2_00ef7a40*); Lk_00ef7a40 fn_00e2004c(Wl_00ef7a40*, int); }
struct B0_00ef7a40 { virtual ~B0_00ef7a40() {} };
struct RO_00ef7a40 : B0_00ef7a40 { virtual void b0(); virtual void b1(); virtual void b2(); virtual void b3(); virtual void b4(); virtual void b5(); u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00ef7a40*)p)->size, 52); } };
struct V48_00ef7a40 { int z[12]; };
struct T_00ef7a40 : RO_00ef7a40, L1_00ef7a40, L2_00ef7a40 { int y[8]; Wl_00ef7a40* w; int x[16]; Hk_00ef7a40<V48_00ef7a40> a; Hk_00ef7a40<int> b; Hk_00ef7a40<void*> p, q; virtual ~T_00ef7a40(); };
T_00ef7a40::~T_00ef7a40() { Hk_00ef7a40<void*>& c = p; for (int i = 0; i < c.n; i++) fn_00df3ff4(c[i], this); c.n = 0; Hk_00ef7a40<void*>& d = q; for (int i = 0; i < d.n; i++) fn_00e017d0(d[i], this); d.n = 0; fn_00e2004c(w, 0x1300); fn_00c922e8(w); }
// as ._ZN10T_00ef7a40D0Ev 00ef7a40
