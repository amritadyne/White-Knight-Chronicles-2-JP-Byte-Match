extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00dde958 { u32 f_0; };
extern __thread Mm_00dde958 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00dde958> struct Hk_00dde958 { T_00dde958* d; int n; int cap; T_00dde958& operator[](int i) { return d[i]; } ~Hk_00dde958() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00dde958), 24); } };
struct A1_00dde958 { virtual void q(); virtual ~A1_00dde958() {} };struct B0_00dde958 { virtual ~B0_00dde958() {} };
struct RO_00dde958 : B0_00dde958 { u16 size; s16 refs; RO_00dde958() : refs(1) {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00dde958*)p)->size, 40); } };

struct E56_00dde958 { int z[14]; };
struct X_00dde958 : RO_00dde958 { int z[2]; virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void w7(); virtual void w8(); virtual void w9(); virtual void w10(); virtual void w11(); virtual void w12(); virtual void w13(); virtual void w14(); virtual void w15();  };
struct X2_00dde958 : X_00dde958, A1_00dde958 { virtual ~X2_00dde958() {} };
struct M_00dde958 : X2_00dde958 { int u[8]; Hk_00dde958<E56_00dde958> a; Hk_00dde958<u16> b; int y[5]; virtual ~M_00dde958() {} };
struct T_00dde958 : M_00dde958 { Hk_00dde958<void*> c; virtual ~T_00dde958(); };
T_00dde958::~T_00dde958() { Hk_00dde958<void*>& b = c; for (int i = 0; i < b.n; i++) fn_00c922e8(b[i]); }
// as ._ZN10T_00dde958D0Ev 00dde958
