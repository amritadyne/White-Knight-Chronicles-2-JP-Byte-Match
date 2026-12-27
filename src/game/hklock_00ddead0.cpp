extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00ddead0 { u32 f_0; };
extern __thread Mm_00ddead0 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00ddead0> struct Hk_00ddead0 { T_00ddead0* d; int n; int cap; T_00ddead0& operator[](int i) { return d[i]; } ~Hk_00ddead0() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ddead0), 24); } };
struct A1_00ddead0 { virtual void q(); virtual ~A1_00ddead0() {} };struct B0_00ddead0 { virtual ~B0_00ddead0() {} };
struct RO_00ddead0 : B0_00ddead0 { u16 size; s16 refs; RO_00ddead0() : refs(1) {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00ddead0*)p)->size, 40); } };

struct E56_00ddead0 { int z[14]; };
struct X_00ddead0 : RO_00ddead0 { int z[2]; virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void w7(); virtual void w8(); virtual void w9(); virtual void w10(); virtual void w11(); virtual void w12(); virtual void w13(); virtual void w14(); virtual void w15();  };
struct X2_00ddead0 : X_00ddead0, A1_00ddead0 { virtual ~X2_00ddead0() {} };
struct M_00ddead0 : X2_00ddead0 { int u[8]; Hk_00ddead0<E56_00ddead0> a; Hk_00ddead0<u16> b; int y[5]; virtual ~M_00ddead0() {} };
struct T_00ddead0 : M_00ddead0 { Hk_00ddead0<void*> c; virtual ~T_00ddead0(); };
T_00ddead0::~T_00ddead0() { Hk_00ddead0<void*>& b = c; for (int i = 0; i < b.n; i++) fn_00c922e8(b[i]); }
// as ._ZN10T_00ddead0D0Ev 00ddead0
