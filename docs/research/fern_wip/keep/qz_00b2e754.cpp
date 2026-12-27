#include "wkc2.h"
extern "C" int fn_00b31d50(void*);
struct Ou { u32 a, b, c, d, e; };
struct Sb { void gt(Ou* o) { u32 a = m_40, w = m_32, v = m_44, t = m_48; m_52 = 1; o->a = a; o->b = w; o->d = v; o->c = v; o->e = t; } void g2(Ou* o) { o->a = m_40; o->b = m_32; o->d = o->c = m_44; o->e = m_48; m_52 = 1; } u32 z[8]; u32 m_32; u8 m_36; u32 m_40, m_44, m_48; bool m_52; u32 m_56; }; struct Gm { u32 rw; Sb b[31]; u64 m[3]; };

Gm g_01550498_;
static inline Sb* gc(u32 i) { return g_01550498_.b + i; }
void f(u32 i, Ou* o) { if (i > 31) __asm__ volatile ("tw 31,1,1"); Sb* b = gc(i); if (fn_00b31d50(b)) __asm__ volatile ("tw 31,1,1"); o->a = b->m_40; u32 w = b->m_32; u32 v = b->m_44; u32 t = b->m_48; o->b = w; o->d = v; o->c = v; o->e = t; b->m_52 = 1; if (t == 2) o->d = v | 0x80000000; }
// as ._Z1fjP2Ou 00b2e754
