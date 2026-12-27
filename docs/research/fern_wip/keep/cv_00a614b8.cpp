#include "wkc2.h"
typedef u32 __attribute__((may_alias)) ua; // read and written through a union in the original
struct Rt { int i; void* p; }; struct Ll { int z[2]; u32 m_8; }; extern "C" { extern const Rt g_011bcfec_; }
static void** __attribute__((noinline)) stub_00a612f0(const Ll*, u32) { void** r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Rt f(const Ll* l, ua i) { if (l) { u32 n = l->m_8; for (u32 k = i; k < n; k++) { void** e = stub_00a612f0(l, k); if (e && *e) { Rt r; r.i = k; r.p = *e; return r; } } } return g_011bcfec_; }
// as ._Z1fPK2Llj 00a614b8
