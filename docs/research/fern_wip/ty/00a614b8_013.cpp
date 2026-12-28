// flags: -O2
#include "wkc2.h"
struct Rt { int i; void* p; }; struct Ll { int z[2]; u32 m_8; }; extern "C" { extern const Rt g_011bcfec_; }
static void** __attribute__((noinline)) stub_00a612f0(const Ll*, int) { void** r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Rt f(const Ll* l, const u32 i) { if (l) { u32 n = l->m_8; for (u32 k = i; k < n; k++) { void** e = stub_00a612f0(l, k); if (e && *e) { Rt r; r.i = k; r.p = *e; return r; } } } return g_011bcfec_; }
// as ._Z1fPK2Llj 00a614b8
