#include "wkc2.h"
struct Yy_00a533d4 { void* m_0; u16 m_4; void* m_8; }; struct Xx_00a533d4 { int z[3]; Yy_00a533d4* m_12; }; struct Pp_00a533d4 { int z; void* m_4; int m_8; char y[44]; void* m_56; int m_60; char x[56]; Xx_00a533d4* m_120; int m_124; }; struct Ft_00a533d4 { int z[15]; int (*m_60)(void*, void*); int y[16]; int (*m_128)(u16); }; extern "C" { extern Ft_00a533d4* g_01531668_[]; void fn_00a3fc2c(void**); }
extern "C" Pp_00a533d4*  fn_00a492c4(u32);
extern "C" { static int __attribute__((noinline)) stub_00a52c10(Xx_00a533d4*, u8*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a533d4(u32 k, u8 v) { Pp_00a533d4* p = fn_00a492c4(k); if (p) { Xx_00a533d4* x = p->m_120; if (x) { u8 b; p->m_8 = 9; b = v; stub_00a52c10(x, &b, 1, 32); Yy_00a533d4* y = x->m_12; if (y) { if (g_01531668_[0]) { if (y->m_8) { p->m_8 = 10; g_01531668_[0]->m_60(y->m_0, y->m_8); y->m_8 = 0; } if (y->m_0) { g_01531668_[0]->m_128(y->m_4); y->m_0 = 0; } } fn_00a3fc2c((void**)&x->m_12); } fn_00a3fc2c((void**)&p->m_120); p->m_124 = 0; } if (p->m_56) fn_00a3fc2c(&p->m_56); p->m_60 = 0; if (p->m_4) fn_00a3fc2c(&p->m_4); } p->m_8 = 1; }
// as ._Z10f_00a533d4jh 00a533d4
