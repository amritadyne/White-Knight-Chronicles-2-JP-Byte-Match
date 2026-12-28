// flags: -O2
#include "wkc2.h"
struct Oe { char z[56]; char m_56[4]; int m_60; u8 m_64; }; struct O2 { char z[68]; int m_68, m_72, m_76, m_80, m_84, m_88; };
static int __attribute__((noinline)) stub_00a4163c(void*, int*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a4189c(void*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(void* p, Oe* o) { u32 h__ = (u32)o; O2* q = (O2*)((Oe*)h__); if (!p || !((Oe*)h__)) return -21; if (!stub_00a4163c(p, &((Oe*)h__)->m_60)) goto er; if (!stub_00a4189c(p, ((Oe*)h__)->m_56)) goto er; if (!stub_00a4189c(p, &((Oe*)h__)->m_64)) goto er; if (o->m_64 == 0) return 0; if (!stub_00a4163c(p, &q->m_68)) goto er; if (!stub_00a4163c(p, &q->m_72)) goto er; if (((Oe*)h__)->m_64 > 1) { if (!stub_00a4163c(p, &q->m_76)) goto er; } if (((Oe*)h__)->m_64 == 4) { if (!stub_00a4163c(p, &q->m_84)) goto er; if (!stub_00a4163c(p, &q->m_80)) goto er; if (!stub_00a4163c(p, &q->m_88)) goto er; } return 0; er: return -10; }
// as ._Z1fPvP2Oe 00a5e604
