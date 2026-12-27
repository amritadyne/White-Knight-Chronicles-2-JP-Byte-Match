#include "wkc2.h"
struct Mt { u8 m_0; int m_4; u32 m_8; int m_12; u32* m_16; };
static u32 __attribute__((noinline)) stub_00a40f50(u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a40d94(Mt*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Mt* m, int* o) { if (!m || m->m_0 != 1) return 2; u32 me; u32 r = stub_00a40f50(&me); if (r) return r; if (m->m_4 && m->m_8 == me) m->m_4++; else { r = stub_00a40d94(m); if (r) return r; r = stub_00a40f50(&m->m_8); if (r) return r; m->m_4++; } if (o) *o = m->m_4; return r; }
// as ._Z1fP2MtPi 00a40bac
