extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00d14340 { u32 f_0; };
extern __thread Mm_00d14340 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00d14340> struct Hk_00d14340 { T_00d14340* d; int n; int cap; T_00d14340& operator[](int i) { return d[i]; } ~Hk_00d14340() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00d14340), 24); } };
struct B0_00d14340 { virtual ~B0_00d14340() {} };
struct RO_00d14340 : B0_00d14340 { u16 size; s16 refs; };
struct X_00d14340 : RO_00d14340 { virtual ~X_00d14340() {} };
struct Y_00d14340 : X_00d14340 { virtual ~Y_00d14340() {} };
struct E_00d14340 { void* a; void* b; u8 c, d; };
struct T_00d14340 : Y_00d14340 { void* r; int z; u8 br, bp; void* p; Hk_00d14340<E_00d14340> a; virtual ~T_00d14340(); };
T_00d14340::~T_00d14340() { Hk_00d14340<E_00d14340>& x = a; for (int i = 0; i < x.n; i++) { E_00d14340& e = x[i]; if (e.c) fn_00c90708(tls_00bdd1b0_0.f_0, e.b); if (e.d) fn_00c90708(tls_00bdd1b0_0.f_0, e.a); } x.n = 0; if (p && bp) fn_00c90708(tls_00bdd1b0_0.f_0, p); if (br && r) fn_00c922e8(r); }
// as ._ZN10T_00d14340D1Ev 00d14340
