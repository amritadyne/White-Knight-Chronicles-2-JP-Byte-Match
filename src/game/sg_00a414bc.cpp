#include "wkc2.h"
struct St_00a414bc { u32 m_0; int m_4; u32 m_8; u32 m_12; int m_16; int m_20; int m_24; };
#define ER(x) { s->m_24 = x; return 0; }
extern "C" { static u32 __attribute__((noinline)) stub_00a410f8(St_00a414bc*, u16*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a41278(St_00a414bc*, void*, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" int fn_00a43938(const char*, int);
u32 f_00a414bc(St_00a414bc* s, char* p) { u32 o = s->m_12; if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (!p) ER(2) u16 n; if (s->m_16 == 1) { n = fn_00a43938(p, 32767) + 1; if (n > 32766) ER(9) } stub_00a410f8(s, &n); if (s->m_24) ER(s->m_24) stub_00a41278(s, p, n); if (s->m_24 == 0 && ((char*)s->m_12)[-1] == 0) return 1; s->m_12 = o; if (s->m_24) return 0; if (((char*)o)[-1]) ER(9) return 1; }
// as ._Z10f_00a414bcP11St_00a414bcPc 00a414bc
