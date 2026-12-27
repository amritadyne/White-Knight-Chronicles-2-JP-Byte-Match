#include "wkc2.h"
struct Nd { u16 m_0; int m_4; void* m_8; int m_12; void* m_16; void* m_20; }; struct Rs { void* m_0; u16 m_4; Nd** m_8; u32 m_12; };
static void* __attribute__((noinline)) stub_00a3fdbc(void**, u32) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Rs* f(void* a, Nd** v, u32 sz) { if (!v) return 0; u16 n = sz / 4; if (!n) return 0; u32 m = 0; for (u16 i = 0; i < n; i++) { Nd* e = v[i]; if (!e || e->m_0 != i || !e->m_20 || !e->m_16 || !e->m_8) return 0; m |= 1 << i; } void* p __attribute__((aligned(16))); stub_00a3fdbc(&p, 16); Rs* r = (Rs*)p; r->m_0 = a; r->m_8 = v; r->m_4 = n; r->m_12 = m; return r; }
// as ._Z1fPvPP2Ndj 00a65ee8
