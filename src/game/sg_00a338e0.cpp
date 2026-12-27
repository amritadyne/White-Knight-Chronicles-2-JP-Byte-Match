#include "wkc2.h"
struct Tq_00a338e0 { u32 m_0; void* m_4; }; struct Rs_00a338e0 { int m_0; u16* m_4; }; extern "C" { extern int g_01531688_[]; }
extern "C" { static u32 __attribute__((noinline)) stub_00a2f624(u32, int*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a33634(Tq_00a338e0*, Rs_00a338e0*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a338e0(Tq_00a338e0* q, Rs_00a338e0* r) { if (!r) return 3; int n = 0; r->m_4 = (u16*)25; r->m_0 = 1; if (!q) { r->m_4 = (u16*)3; return 3; } if (!q->m_0) { r->m_4 = (u16*)29; return 29; } if (!g_01531688_[0]) { r->m_4 = (u16*)22; return 22; } if (q->m_4) { u32 e = stub_00a2f624((u32)q->m_4, &n); r->m_4 = (u16*)e; if (e) return e; if (!n) return e; stub_00a33634(q, r); return (u32)r->m_4; } r->m_4 = (u16*)1; return 1; }
// as ._Z10f_00a338e0P11Tq_00a338e0P11Rs_00a338e0 00a338e0
