#include "wkc2.h"
struct Rt_00a61690 { u32 i; u32 p; }; struct Ll_00a61690 { int z[3]; int m_12; u32 m_16; }; extern "C" { extern const Rt_00a61690 g_011bcfec_; }
extern "C" { static u32* __attribute__((noinline)) stub_00a6132c(const Ll_00a61690*, Rt_00a61690) { u32* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
Rt_00a61690 f_00a61690(const Ll_00a61690* l, u32* p) { if (!l) return g_011bcfec_; if (!p) return g_011bcfec_; Rt_00a61690 r; u32* q = p - 1; r.i = ((u32)q - l->m_16) / (l->m_12 + 4); r.p = *q; if (p == stub_00a6132c(l, r)) return r; return g_011bcfec_; }
// as ._Z10f_00a61690PK11Ll_00a61690Pj 00a61690
