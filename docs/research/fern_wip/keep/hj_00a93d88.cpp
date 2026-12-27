#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
static inline int bs(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }
static inline int bu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Mi { int a, b, c; }; struct Mj { int a, b, c; }; struct Rs { char z[20]; char* m_20; char z1[16]; struct Mh* m_40; int m_44; int m_48; }; struct Mh { int a, b; }; extern "C" Rs* fn_00a93b0c(int, const char*);
int f(int id, int i, int j, Mi* o) { Rs* s = fn_00a93b0c(id, "GetWaveMarkerInfo"); if (!s || !s->m_40 || i < 0 || s->m_48 - 1 < i || j < 0) return 0; const int* p = (const int*)(s->m_40 + 1); if ((int)le(p[i * 2]) - 1 < j) return 0; const Mj* m = &((const Mj*)(s->m_20 + (u32)le(p[i * 2 + 1])))[j]; if (!o) return 1; o->b = le(m->b); o->c = le(m->c); o->a = (int)(s->m_20 + le(m->a)); return 1; }
// as ._Z1fiiiP2Mi 00a93d88
