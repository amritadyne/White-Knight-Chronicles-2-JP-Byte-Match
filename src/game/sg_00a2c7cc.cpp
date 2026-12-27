#include "wkc2.h"
extern "C" { u32 fn_00a2e6f8(u32); u32 fn_00a32a04(); u32 fn_00a329c8(); }
static inline u32 g1() { return fn_00a2e6f8(fn_00a32a04()); }
static inline u32 g2() { return fn_00a2e6f8(fn_00a329c8()); }
struct Gx_00a2c7cc { char z[4228]; u32 m_4228; }; extern "C" { extern Gx_00a2c7cc* g_014313c0_[]; }
struct Ss_00a2c7cc { char z[188]; int m_x; int y[2]; int m_200; };
extern "C" u32 fn_00a3625c(Ss_00a2c7cc*, u32, int);
u32 f_00a2c7cc(Ss_00a2c7cc* s, u32 x) { u32 e = g1(); if (e) return e; u32 r = s->m_200 == 1 ? fn_00a3625c(s, x, 4) : fn_00a3625c(s, x, 2); if (s->m_x && r && r != 31) g_014313c0_[0]->m_4228 = 0; u32 q = g2(); return q ? q : r; }
// as ._Z10f_00a2c7ccP11Ss_00a2c7ccj 00a2c7cc
