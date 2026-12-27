#include "wkc2.h"
extern "C" { u32 fn_00a2e6f8(u32); u32 fn_00a32a04(); u32 fn_00a329c8(); }
static inline u32 g1() { return fn_00a2e6f8(fn_00a32a04()); }
static inline u32 g2() { return fn_00a2e6f8(fn_00a329c8()); }
struct Ft_00a2b070 { int z[12]; u32 (*m_48)(int); }; extern "C" { extern Ft_00a2b070* g_01531660_; }
u32 f_00a2b070(u32* o, int a) { u32 r = g1(); if (r) return r; if (!o) return 3; u32 e = 0; if (g_01531660_) *o = g_01531660_->m_48(a); else { e = 15; *o = 0; } u32 q = g2(); return q ? q : e; }
// as ._Z10f_00a2b070Pji 00a2b070
