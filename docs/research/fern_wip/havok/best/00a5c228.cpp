#include "wkc2.h"
extern "C" void* memcpy(void*, const void*, unsigned int);
struct Ms { int a, b, c, d, e, f, g, h, i; }; struct Rq; struct Ev { int m_0, m_4, m_8, m_12, m_16, m_20; int* m_24; void (*m_28)(); int m_32; int m_36[9]; Rq* m_72; }; struct R9 { int v[9]; };
struct Rq { int y[2]; int m_8; int m_12; int z[3]; R9 m_28; }; struct Sb { char z[52]; int m_52; char y[12]; int m_68; }; struct Vt { int z[3]; int (*m_12)(Sb*, Ev*); }; extern "C" { extern const Vt g_013544c4_; void fn_00a5c6e4(); }
static Ms __attribute__((noinline)) stub_00a5e5c4(int, int, int, int, u32, int) { Ms r; __asm__ volatile ("" : "=m"(r) : : "memory"); return r; }
static inline void fl(Ev* e, Ms m) { e->m_0 = m.a; e->m_4 = m.b; e->m_8 = m.c; e->m_12 = m.d; e->m_16 = m.e; e->m_20 = m.f; e->m_32 = m.i; }
static inline void fr(Ev& e, const Ms& m) { e.m_0 = m.a; e.m_4 = m.b; e.m_8 = m.c; e.m_12 = m.d; e.m_16 = m.e; e.m_20 = m.f; e.m_32 = m.i; }
int f(Rq* q, Sb* s, int a, int b) { int r = -26; if (q->m_8 == 0) { Ev e; const Ms& m = stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12); e.m_0 = m.a; e.m_4 = m.b; e.m_8 = m.c; e.m_12 = m.d; e.m_16 = m.e; e.m_20 = m.f; e.m_32 = m.i; e.m_36[0] = q->m_28.v[0]; e.m_36[1] = q->m_28.v[1]; e.m_36[2] = q->m_28.v[2]; e.m_36[3] = q->m_28.v[3]; e.m_36[4] = q->m_28.v[4]; e.m_36[5] = q->m_28.v[5]; e.m_36[6] = q->m_28.v[6]; e.m_36[7] = q->m_28.v[7]; e.m_36[8] = q->m_28.v[8]; e.m_24 = e.m_36; e.m_28 = fn_00a5c6e4; e.m_72 = q; r = g_013544c4_.m_12(s, &e); ((int*)q)[13] = s->m_68; q->m_8 = s->m_68; } return r; }
// as ._Z1fP2RqP2Sbii 00a5c228
