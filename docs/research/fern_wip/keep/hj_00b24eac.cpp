#include "wkc2.h"
struct Pz { u32 a, b; };
struct Nc { u16 a; s8 b; u8 c; u8 d; s8 e; u8 f, g; s8 h[4]; float m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40, m_44, m_48; Pz m_52, m_60; };
static inline void st(float* q, float x, float y, float z, float w) { q[0] = x; q[1] = y; q[2] = z; q[3] = w; }
static inline void su(float* q, float x) { q[0] = x; q[1] = x; q[2] = x; q[3] = x; }
void f(Nc* p) { Pz* q = &p->m_52; q->a = 0; q->b = 0; Pz* r = &p->m_60; r->b = 0; r->a = 0; float x = 0.0f; p->a = 0; p->m_24 = x; p->m_20 = x; p->m_16 = x; p->m_12 = x; p->m_40 = x; p->m_36 = x; p->m_32 = x; p->m_28 = x; p->b = -1; if (p->m_48 == 0) x = 1.0f; p->m_44 = x; p->c = 1; p->d = 4; p->e = -1; p->f = 0; p->g = 0; p->h[0] = -128; p->h[1] = -128; p->h[2] = -128; p->h[3] = -128; }
// as ._Z1fP2Nc 00b24eac
