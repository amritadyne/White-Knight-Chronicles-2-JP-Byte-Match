#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
static inline int bs(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }
static inline int bu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Mi_00a93d88 { char* a; int b, c; }; struct Mj_00a93d88 { int a, b, c; }; struct Rs_00a93d88 { char z[20]; char* m_20; char z1[16]; struct Mh_00a93d88* m_40; int m_44; int m_48; }; struct Mh_00a93d88 { int a, b; int p[1]; }; extern "C" { static Rs_00a93d88* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Rs_00a93d88* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00a93d88(int id, int i, int j, Mi_00a93d88* o) { Rs_00a93d88* s = stub_00a93b0c(id, "GetWaveMarkerInfo"); if (!s || !s->m_40 || i < 0 || s->m_48 - 1 < i || j < 0) return 0; if ((int)le(s->m_40->p[i * 2]) - 1 < j) return 0; const Mj_00a93d88* m = &((const Mj_00a93d88*)(s->m_20 + (u32)le(s->m_40->p[i * 2 + 1])))[j]; if (!o) return 1; o->a = (char*)(s->m_20 + le(m->a)); o->b = le(m->b); o->c = le(m->c); return 1; }
// as ._Z10f_00a93d88iiiP11Mi_00a93d88 00a93d88
