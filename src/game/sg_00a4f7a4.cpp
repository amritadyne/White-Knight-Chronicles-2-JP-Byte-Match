#include "wkc2.h"
struct Dv_00a4f7a4; struct Qk_00a4f7a4 { char z[12]; int m_12; Dv_00a4f7a4* m_16; }; struct Tt_00a4f7a4 { char z[12]; Qk_00a4f7a4* m_12; }; struct Ob_00a4f7a4 { char z[12]; char* m_12; }; struct Sy_00a4f7a4 { int m_0, m_4, m_8; char z[108]; Tt_00a4f7a4* m_120; Ob_00a4f7a4* m_124[2]; };
extern "C" u32 fn_00a3ca70(Dv_00a4f7a4*, int*);
extern "C" int fn_00a442bc(void*);
extern "C" { static void __attribute__((noinline)) stub_00a4f28c(Sy_00a4f7a4*) { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a4f7a4(Sy_00a4f7a4* s) { int n = 0; u32 r = fn_00a3ca70(s->m_120->m_12->m_16, &n); if (r == 0 && n) { for (u32 i = 0; i < 2; i++) { Ob_00a4f7a4* o = s->m_124[i]; if (o) { fn_00a442bc(o->m_12 + 20); fn_00a442bc(o->m_12 + 28); fn_00a442bc(o->m_12 + 40); } } if (s->m_8 == 2) { stub_00a4f28c(s); s->m_8 = 12; } } return r; }
// as ._Z10f_00a4f7a4P11Sy_00a4f7a4 00a4f7a4
