#include "wkc2.h"
struct Cn_00a2f358 { char z[1068]; u32 m_1068; char x[20]; int m_1092; void* m_1096; void* m_1100; char w[136]; void (*m_1240)(void*); int m_1244; };
struct F1_00a2f358 { int z[22]; u32 (*m_88)(void*, void*); u32 (*m_92)(void*, void*); }; struct F2_00a2f358 { int z[9]; u32 (*m_36)(void*, void*); }; extern "C" { extern F1_00a2f358* g_01531654_; extern F2_00a2f358* g_01531664_; }
extern "C" { static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a2f358(Cn_00a2f358* c, void* a, void* b) { if (c->m_1092 == 2) return stub_00a2e6f8(g_01531664_->m_36(c->m_1100, a)); u32 r = stub_00a2e6f8(g_01531654_->m_88(c->m_1096, a)); if (r) return r; return stub_00a2e6f8(g_01531654_->m_92(c->m_1096, b)); }
// as ._Z10f_00a2f358P11Cn_00a2f358PvS1_ 00a2f358
