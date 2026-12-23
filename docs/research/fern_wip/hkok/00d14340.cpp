extern "C" void stub_any();
#include "wkc2.h"
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct B0 { virtual ~B0() {} };
struct RO : B0 { u16 size; s16 refs; };
struct X : RO { virtual ~X() {} };
struct Y : X { virtual ~Y() {} };
struct E { void* a; void* b; u8 c, d; };
struct T : Y { void* r; int z; u8 br, bp; void* p; Hk<E> a; virtual ~T(); };
T::~T() { Hk<E>& x = a; for (int i = 0; i < x.n; i++) { E& e = x[i]; if (e.c) fn_00c90708(tls_00bdd1b0_0.f_0, e.b); if (e.d) fn_00c90708(tls_00bdd1b0_0.f_0, e.a); } x.n = 0; if (p && bp) fn_00c90708(tls_00bdd1b0_0.f_0, p); if (br && r) fn_00c922e8(r); }
// as ._ZN1TD1Ev 00d14340
