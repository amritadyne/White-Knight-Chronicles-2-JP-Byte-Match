extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00d15348 { u32 f_0; };
extern __thread Mm_00d15348 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00d15348> struct Hk_00d15348 { T_00d15348* d; int n; int cap; T_00d15348& operator[](int i) { return d[i]; } ~Hk_00d15348() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00d15348), 24); } };
struct B0_00d15348 { virtual ~B0_00d15348() {} };
struct RO_00d15348 : B0_00d15348 { u16 size; s16 refs; };
struct X_00d15348 : RO_00d15348 { virtual ~X_00d15348() {} };
struct Y_00d15348 : X_00d15348 { virtual ~Y_00d15348() {} };
struct E_00d15348 { void* a; void* b; u8 c, d; };
struct T_00d15348 : Y_00d15348 { void* r; int z; u8 br, bp; void* p; Hk_00d15348<E_00d15348> a; virtual ~T_00d15348(); };
T_00d15348::~T_00d15348() { Hk_00d15348<E_00d15348>& x = a; for (int i = 0; i < x.n; i++) { E_00d15348& e = x[i]; if (e.c) fn_00c90708(tls_00bdd1b0_0.f_0, e.b); if (e.d) fn_00c90708(tls_00bdd1b0_0.f_0, e.a); } x.n = 0; if (p && bp) fn_00c90708(tls_00bdd1b0_0.f_0, p); if (br && r) fn_00c922e8(r); }
// as ._ZN10T_00d15348D1Ev 00d15348
