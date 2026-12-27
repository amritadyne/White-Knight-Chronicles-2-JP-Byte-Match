#include "wkc2.h"
extern "C" { void fn_00b31d28(void*); void fn_00b31fa8(void*); void fn_00bc8050(void*); void fn_00bc8060(void*); void fn_00bc8070(void*); void fn_00bc8080(void*); }
struct Hp_00b2efd8 { u32 z[7]; Hp_00b2efd8() { fn_00b31d28(this); } ~Hp_00b2efd8() { fn_00b31fa8(this); } };
struct Sb_00b2efd8 { Hp_00b2efd8 h; u32 y; u32 m_32; u8 m_36; u32 m_40; u32 m_44; u32 m_48; u8 m_52; u32 m_56; Sb_00b2efd8() { m_56 = 0; m_32 = 0; m_36 = 0; m_44 = 0; m_48 = 0; m_52 = 0; } };
struct Al_00b2efd8 { char c; Al_00b2efd8() { fn_00bc8050(this); } ~Al_00b2efd8() { fn_00bc8080(this); } }; struct Al2_00b2efd8 { char c; Al2_00b2efd8() { fn_00bc8060(this); } ~Al2_00b2efd8() { fn_00bc8070(this); } };
struct Zr_00b2efd8 { u32 v; Zr_00b2efd8() : v(0) {} };
template <int N> struct St_00b2efd8 { static Zr_00b2efd8 v; }; template <int N> Zr_00b2efd8 St_00b2efd8<N>::v;
extern u32 g_rw; extern Sb_00b2efd8 g_b[31]; extern u64 g_m[3];
extern "C" Sb_00b2efd8* stub_f0_00b2efd8(u32 i) { g_rw = 0; return g_b + i; }
extern "C" u64* stub_f1_00b2efd8() { return g_m; }
Al_00b2efd8 ga; Al2_00b2efd8 gb;
Sb_00b2efd8 g_b[31];
u32 g_rw; u64 g_m[3];
extern "C" Zr_00b2efd8* stub_u1_00b2efd8() { return &St_00b2efd8<1>::v; } extern "C" Zr_00b2efd8* stub_u2_00b2efd8() { return &St_00b2efd8<2>::v; }
// as ._Z41__static_initialization_and_destruction_0ii 00b2efd8
// as ._GLOBAL__D_stub_f0_00b2efd8 00b2f1c4
// as ._GLOBAL__I_stub_f0_00b2efd8 00b2f1d4
