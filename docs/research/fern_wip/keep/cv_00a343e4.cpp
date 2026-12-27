#include "wkc2.h"
struct Ow { char z[1092]; int m_1092; }; struct B16 { int v[4]; }; struct B12 { int v[3]; }; struct Rq { Ow* m_0; u8 m_4; int m_8; B16 m_12; B16 m_28; B12 m_44; u32 m_56; int y[2]; int m_68, m_72; }; struct St { volatile u32 m_0; B16 m_4, m_20; B12 m_36; }; struct Ar { u8 a; Ow* b; St* c; };
static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a423b0(void*, int, int, u32, int, void (*)(), Ar*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a316d8();
u32 f(Rq* q, St* s, void* x) { Ow* w = q->m_0; if (!w) return 3; if (w->m_1092 == 4) return 14; s->m_4 = q->m_12; s->m_20 = q->m_28; s->m_36 = q->m_44; Ar a; u32 e; if (q->m_56 > 1398) { a.a = q->m_4 | 80; a.b = w; a.c = s; e = stub_00a423b0(x, q->m_8, q->m_72, q->m_56, q->m_68, fn_00a316d8, &a); } else { a.a = q->m_4; a.b = w; a.c = s; e = stub_00a423b0(x, q->m_8, q->m_72, q->m_56, q->m_68, fn_00a316d8, &a); } if (e) { if (s->m_0 == 0) s->m_0 = stub_00a2e6f8(e); } return s->m_0; }
// as ._Z1fP2RqP2StPv 00a343e4
