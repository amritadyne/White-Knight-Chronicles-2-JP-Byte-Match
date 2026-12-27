#include "wkc2.h"
extern "C" { void fn_00b31d28(void*); void fn_00b31fa8(void*); void fn_00bc8050(void*); void fn_00bc8060(void*); void fn_00bc8070(void*); void fn_00bc8080(void*); }
struct Hp { u32 z[7]; Hp() { fn_00b31d28(this); } ~Hp() { fn_00b31fa8(this); } };
struct Sb { Hp h; u32 y; u32 m_32; u8 m_36; u32 m_40; u32 m_44; u32 m_48; u8 m_52; u32 m_56; Sb() { m_56 = 0; m_32 = 0; m_36 = 0; m_44 = 0; m_48 = 0; m_52 = 0; } };
struct Al { char c; Al() { fn_00bc8050(this); } ~Al() { fn_00bc8080(this); } }; struct Al2 { char c; Al2() { fn_00bc8060(this); } ~Al2() { fn_00bc8070(this); } };
struct Zr { u32 v; Zr() : v(0) {} };
template <int N> struct St { static Zr v; }; template <int N> Zr St<N>::v;
struct Bs { Sb b[31]; Bs() {} ~Bs() {} };
struct Gm { u32 rw; Bs a; u64 m[3]; };
extern Gm g_01550498_;
Sb* f0(u32 i) { return g_01550498_.a.b + i; }
Al ga; Al2 gb;
Gm g_01550498_;
void p1(u32* a) { *a = 1; }
Zr* u1() { return &St<1>::v; } Zr* u2() { return &St<2>::v; }
// as ._Z41__static_initialization_and_destruction_0ii 00b2efd8
