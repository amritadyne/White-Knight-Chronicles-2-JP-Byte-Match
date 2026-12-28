// flags: -O2
#include "wkc2.h"
struct Ky { u16 z[3]; u16 m_6; u32 y[3]; u32 m_20; }; struct Ot { float m_0; u32 m_4, m_8; void st(u32 a, u32 b, float w) { m_4 = a; m_8 = b; m_0 = w; } void s2(u32 a, u32 b, float w) { m_0 = w; m_4 = a; m_8 = b; } void s3(u32 a, u32 b, float w) { m_8 = b; m_0 = w; m_4 = a; } };
static inline u32 ub(const u16* k, u32 n, u32 t) { u32 lo = 0, hi = n; while (lo < hi) { u32 m = (lo + hi) >> 1; if (k[m] <= t) lo = m + 1; else hi = m; } return lo; }
static inline u32 uc(const u16* k, u32 n, u32 t) { u32 lo = 0, hi = n; while (lo < hi) { u32 m = (lo + hi) >> 1; if (k[m] > t) hi = m; else lo = m + 1; } return lo; }
void f(void*, const Ky* k, char* b, Ot* o, float t) { if (t < 0.0f) t = 0.0f; u32 ti = (u32)t; u32 n = k->m_6; const u16* p = (const u16*)(b + k->m_20); u32 h__ = (u32)p; if (p[0] > ti || n <= 1) { o->st(0, 0, 0.0f); return; } if (p[n - 1] <= ti) { o->st(n - 1, n - 1, 0.0f); return; } u32 i = ub(p, n, ti); o->m_4 = i - 1; o->m_8 = i; o->m_0 = (t - (float)((const u16*)h__)[i - 1]) / (float)(p[i] - p[i - 1]); }
// as ._Z1fPvPK2KyPcP2Otf 00b26958
