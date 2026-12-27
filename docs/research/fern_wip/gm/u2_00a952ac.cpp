#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Tb { u32 a[2]; u32 v[1]; }; struct T2 { u32 a[2]; u32 v[1][2]; }; struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[4]; E5 v[1]; }; struct Rs { u32 z0[5]; char* m_20; u32 z24; T2* m_28; int m_32; Tb* m_36; T2* m_40; T2* m_44; int m_48; Tb* m_52; int m_56; T2* m_60; int m_64; u32 z68[3]; Tb* m_80; int m_84; u32 z88[2]; T5* m_96; int m_100; T5* m_104; int m_108; u32 z112[29]; int m_x; u32 q[50]; };
static Rs* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Rs* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
char* f(int id, int k, int* n) { Rs* r = stub_00a93b0c(id, "FindRgn"); if (r && r->m_28 && k >= 0 && k <= r->m_32 - 1) { *n = le(r->m_28->v[k][0]); if (*n > 0) { int o = le(r->m_28->v[k][1]); if (o > 0) return r->m_20 + o; } } return 0; }
// as ._Z1fiiPi 00a952ac
