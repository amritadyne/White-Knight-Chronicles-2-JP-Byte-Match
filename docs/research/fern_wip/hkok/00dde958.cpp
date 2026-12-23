extern "C" void stub_any();
#include "wkc2.h"
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct A1 { virtual void q(); virtual ~A1() {} };struct B0 { virtual ~B0() {} };
struct RO : B0 { u16 size; s16 refs; RO() : refs(1) {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 40); } };

struct E56 { int z[14]; };
struct X : RO { int z[2]; virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void w7(); virtual void w8(); virtual void w9(); virtual void w10(); virtual void w11(); virtual void w12(); virtual void w13(); virtual void w14(); virtual void w15();  };
struct X2 : X, A1 { virtual ~X2() {} };
struct M : X2 { int u[8]; Hk<E56> a; Hk<u16> b; int y[5]; virtual ~M() {} };
struct T : M { Hk<void*> c; virtual ~T(); };
T::~T() { Hk<void*>& b = c; for (int i = 0; i < b.n; i++) fn_00c922e8(b[i]); }
// as ._ZN1TD0Ev 00dde958
