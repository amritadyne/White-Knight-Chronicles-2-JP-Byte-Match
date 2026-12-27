#include "wkc2.h"
struct A2_00a51de8 { char z[56]; u32 m_56; void* m_60; char m_64[28]; char m_92[28]; void* m_120; u32 m_124; }; struct Aa_00a51de8 { int z[2]; void* m_8; A2_00a51de8* m_12; };
extern "C" { int fn_00a40024(void*, u32); u32 fn_00a3c840(void*, u32, int); }
extern "C" { static void __attribute__((noinline)) stub_00a51b6c(Aa_00a51de8*) { __asm__ volatile ("" : : : "memory"); } }
Aa_00a51de8* f_00a51de8(void* a, u32 n, void* b) { Aa_00a51de8* p = 0; fn_00a40024((void*)((u32)&p & ~15), 16); if (p) { fn_00a40024(&p->m_12, 192); if (p->m_12) { p->m_8 = a; if (fn_00a3c840(p->m_12->m_92, n, 0) == 0) { p->m_12->m_56 = n; p->m_12->m_124 = (n / 1616 + 1) * 4; if (fn_00a3c840(p->m_12->m_64, (u32)b, 0) == 0) { p->m_12->m_60 = b; fn_00a40024(&p->m_12->m_120, p->m_12->m_124 * 4); if (p->m_12->m_120) return p; } } } } stub_00a51b6c(p); return 0; }
// as ._Z10f_00a51de8PvjS_ 00a51de8
