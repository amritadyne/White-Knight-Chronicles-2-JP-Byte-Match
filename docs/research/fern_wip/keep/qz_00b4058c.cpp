#include "wkc2.h"
struct Bf { u32* m_0; u32 m_4; u32 m_8; u32 m_12; u32 m_16; void al(int k) {  } };
struct B2 { u32 z[2]; u32 m_16; void al() { u32 q = m_16; if (q & 15) { u32 n = 4 - ((q & 15) >> 2); u32* p = (u32*)q; for (u32 i = 0; i < n; i++) *p++ = 0; m_16 = q + n * 4; } } void st(u32 e) { m_16 = e; } };
struct Tk { u32 a, b; Bf* m_8; }; extern "C" void fn_00b402b8(Bf*, int);
void* f(Tk* t, u32 n) { if (t->m_8->m_4 < n) __asm__ volatile ("tw 31,1,1"); fn_00b402b8(t->m_8, 0); Bf* b = t->m_8; B2* c = (B2*)&b->m_8; c->al(); u32 p = c->m_16; u32 e = p + n; u32 l = (p + 128) & ~127; c->m_16 = p + 4; u32 o = b->m_0[0]; u32 a = p - o + b->m_0[1]; *(u32*)p = a | 0x20000000; if (e > l) { a += l - p; do { *(u32*)l = a | 0x20000000; l += 128; a += 128; } while (e > l); c->m_16 = l - 124; } c->m_16 = e; return (void*)p; }
// as ._Z1fP2Tkj 00b4058c
