#include "wkc2.h"
extern "C" { void fn_00b31d28(void*); void fn_00b31fa8(void*); void fn_00bc8050(void*); void fn_00bc8060(void*); void fn_00bc8070(void*); void fn_00bc8080(void*); }
struct Hp { u32 z[7]; Hp() { fn_00b31d28(this); } ~Hp() { fn_00b31fa8(this); } };
struct Sb { Hp h; u32 y; u32 m_32; u8 m_36; u32 m_40; u32 m_44; u32 m_48; u8 m_52; u32 m_56; Sb() { m_56 = 0; m_32 = 0; m_36 = 0; m_44 = 0; m_48 = 0; m_52 = 0; } };
struct Al { char c; Al() { fn_00bc8050(this); } ~Al() { fn_00bc8080(this); } }; struct Al2 { char c; Al2() { fn_00bc8060(this); } ~Al2() { fn_00bc8070(this); } };
struct Zr { u32 v; Zr() : v(0) {} };
template <int N> struct St { static Zr v; }; template <int N> Zr St<N>::v;
extern u32 g_rw; extern Sb g_b[31]; extern u64 g_m[3];
extern "C" Sb* stub_f0_00b2efd8(u32 i) { g_rw = 0; return g_b + i; }
extern "C" u64* stub_f1_00b2efd8() { return g_m; }
Al ga; Al2 gb;
Sb g_b[31];
u32 g_rw; u64 g_m[3];
extern "C" Zr* stub_u1_00b2efd8() { return &St<1>::v; } extern "C" Zr* stub_u2_00b2efd8() { return &St<2>::v; }
// as ._Z41__static_initialization_and_destruction_0ii 00b2efd8
// as ._GLOBAL__D_stub_f0_00b2efd8 00b2f1c4
// as ._GLOBAL__I_stub_f0_00b2efd8 00b2f1d4
