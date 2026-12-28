#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
static inline char* rp(int o, char* b) { return o ? b + le(o) : 0; }
struct Cr { int m_0, m_4, m_8, m_12, m_16, m_20, m_24, m_28; }; struct Ct { char z[20]; char* m_20; char y[88]; char* m_112; int m_116; }; struct Ho { char* m_0; int m_4, m_8; char *m_12, *m_16; };
static inline const char* rs(int o, char* b) { if (o) return b + le(o); return ""; }
extern "C" { void fn_00a96130(Ho*); int fn_00bc97a0(const char*, const char*); }
int f(Ho* o, Ct* c, const char* n) { fn_00a96130(o); int k = 0; if (c->m_112) { Cr* r = (Cr*)(c->m_112 + 8); int i = 0, j = 0; while (j <= 0) { if (i >= c->m_116) { j++; i = 0; continue; } Cr* e = &r[i]; int t = le(e->m_8); if (t == j) { char* b = c->m_20; const char* s = e->m_4 ? b + le(e->m_4) : ""; if (fn_00bc97a0(s, n) == 0 && t == 0) { char* d = c->m_20; o->m_0 = b; o->m_4 = le(e->m_12); o->m_8 = le(e->m_20); o->m_12 = rp(e->m_24, d); o->m_16 = rp(e->m_28, d); k++; } } i++; } } return k; }
// as ._Z1fP2HoP2CtPKc 00a9614c
