extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00e899b0 { u32 f_0; };
extern __thread Mm_00e899b0 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00e899b0> struct Hk_00e899b0 { T_00e899b0* d; int n; int cap; T_00e899b0& operator[](int i) { return d[i]; } ~Hk_00e899b0() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00e899b0), 24); } };
struct E_00e899b0 { int z; Hk_00e899b0<u16> a; };
struct V4_00e899b0 { int z[4]; };
struct stub_B_00e899b0 { virtual ~stub_B_00e899b0(); int z[39]; };
struct T_00e899b0 : stub_B_00e899b0 { Hk_00e899b0<V4_00e899b0> a; Hk_00e899b0<int> b[3]; int n; int m; E_00e899b0* d; virtual ~T_00e899b0(); };
T_00e899b0::~T_00e899b0() { for (int i = 0; i < n; i++) d[i].~E_00e899b0(); fn_00c90708(tls_00bdd1b0_0.f_0, d); }
// as ._ZN10T_00e899b0D1Ev 00e899b0
