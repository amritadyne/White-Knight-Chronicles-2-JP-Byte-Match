#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Tb { u32 a[2]; u32 v[1]; }; struct T2 { u32 a[2]; u32 v[1][2]; }; struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[2]; E5 v[1]; }; struct Rs { u32 z0[5]; char* m_20; u32 z24; T2* m_28; int m_32; Tb* m_36; T2* m_40; T2* m_44; int m_48; Tb* m_52; int m_56; struct TE* m_60; int m_64; u32 z68[3]; Tb* m_80; int m_84; u32 z88[2]; T5* m_96; int m_100; T5* m_104; int m_108; u32 z112[29]; int m_x; u32 q[50]; };
struct E8 { u32 m_0, m_4; }; struct TE { u32 a[2]; E8 v[1]; }; struct S1 { u32 a, m_4; u32 m_8[1]; };
static Rs* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Rs* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
struct Mk { u32 a, b, c; };
int f(int id, int i, int j, Mk* o) { Rs* r = stub_00a93b0c(id, "GetWaveMarkerInfo"); int k = 0; if (r && r->m_40 && i >= 0 && i <= r->m_48 - 1 && j >= 0 && j <= (int)le(r->m_40->v[i][0]) - 1) { Mk* m = (Mk*)(r->m_20 + le(r->m_40->v[i][1])) + j; k = 1; if (o) { o->a = (int)r->m_20 + le(m->a); o->b = le(m->b); o->c = le(m->c); } } return k; }
// as ._Z1fiiiP2Mk 00a93d88
