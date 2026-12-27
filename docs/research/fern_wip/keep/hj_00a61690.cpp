#include "wkc2.h"
struct Rt { u32 i; u32 p; }; struct Ll { int z[3]; int m_12; u32 m_16; }; extern "C" { extern const Rt g_011bcfec_; }
static u32* __attribute__((noinline)) stub_00a6132c(const Ll*, Rt) { u32* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Rt f(const Ll* l, u32* p) { if (!l) return g_011bcfec_; if (!p) return g_011bcfec_; u32* q = p - 1; Rt r; r.p = *q; r.i = ((u32)q - l->m_16) / (l->m_12 + 4); if (p == stub_00a6132c(l, r)) return r; return g_011bcfec_; }
// as ._Z1fPK2LlPj 00a61690
