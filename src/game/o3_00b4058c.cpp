#include "wkc2.h"
typedef u32 __attribute__((may_alias)) ua; // read and written through a union in_00b4058c the original
struct Bf_00b4058c { u32* m_0; u32 m_4; u32 m_8; u32 m_12; u32 m_16; void al(int k) {  } };
struct B2_00b4058c { u32 z[2]; void* m_16; void al() { u32 q = (u32)m_16; if (q & 15) { ua n = 4 - ((q & 15) >> 2); u32* p = (u32*)q; for (u32 i = 0; i < n; i++) *p++ = 0; m_16 = (void*)(q + n * 4); } } void st(u32 e) { m_16 = (void*)e; } };
struct Tk_00b4058c { u32 a, b; Bf_00b4058c* m_8; }; extern "C" { static void __attribute__((noinline)) stub_00b402b8(Bf_00b4058c*, int) { __asm__ volatile ("" : : : "memory"); } }
void* f_00b4058c(Tk_00b4058c* t, u32 n) { if (t->m_8->m_4 < n) __asm__ volatile ("tw 31,1,1"); stub_00b402b8(t->m_8, 0); Bf_00b4058c* b = t->m_8; B2_00b4058c* c = (B2_00b4058c*)&b->m_8; c->al(); u32 p = (u32)c->m_16; u32 e = p + n; u32 l = (p + 128) & ~127; c->m_16 = (void*)(p + 4); u32 o = b->m_0[0]; u32 a = p - o + b->m_0[1]; *(u32*)p = a | 0x20000000; if (e > l) { a += l - p; do { *(u32*)l = a | 0x20000000; l += 128; a += 128; } while (e > l); c->m_16 = (void*)(l - 124); } c->m_16 = (void*)e; return (void*)p; }
// as ._Z10f_00b4058cP11Tk_00b4058cj 00b4058c
