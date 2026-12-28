#include "wkc2.h"
struct Oo { u8 c[8]; }; struct Pp { int a, b; }; struct Ad { u32 m_0; u8 m_4[16]; u32 m_20; };
static void __attribute__((noinline)) stub_00a3cfac(void*, const void*) { __asm__ volatile ("" : : : "memory"); }
u32 f(const Ad* a, u32* fam, Oo* o, u16* p, u16* q) { if (!a || !fam || !o || !p || !q) return 3; *p = a->m_20; *fam = a->m_0; *q = 0; switch (a->m_0) { case 4: case 5: case 8: __builtin_memcpy(o, a->m_4, 8); return 0; case 1: case 2: case 3: { Pp t; stub_00a3cfac(&t, a->m_4); *(Pp*)o = t; return 0; } case 6: case 7: __builtin_memcpy(o, a->m_4, 8); *q = a->m_20; return 0; default: return 3; } }
// as ._Z1fPK2AdPjP2OoPtS6_ 00a2d648
