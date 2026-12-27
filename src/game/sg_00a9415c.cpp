#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Tb_00a9415c { u32 a[2]; u32 v[1]; }; struct T2_00a9415c { u32 a[2]; u32 v[1][2]; }; struct E5_00a9415c { u32 m_0, m_4, m_8; }; struct T5_00a9415c { u32 a[2]; E5_00a9415c v[1]; }; struct Rs_00a9415c { u32 z0[5]; char* m_20; u32 z24; T2_00a9415c* m_28; int m_32; Tb_00a9415c* m_36; T2_00a9415c* m_40; T2_00a9415c* m_44; int m_48; Tb_00a9415c* m_52; int m_56; struct TE_00a9415c* m_60; int m_64; u32 z68[3]; Tb_00a9415c* m_80; int m_84; u32 z88[2]; T5_00a9415c* m_96; int m_100; T5_00a9415c* m_104; int m_108; u32 z112[29]; int m_x; u32 q[50]; };
struct E8_00a9415c { u32 m_0, m_4; }; struct TE_00a9415c { u32 a[2]; E8_00a9415c v[1]; }; struct S1_00a9415c { u32 a, m_4; u32 m_8[1]; };
extern "C" { static Rs_00a9415c* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Rs_00a9415c* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
struct Sm_00a9415c { signed char m_0, m_1; short m_2; short m_4, m_6; }; struct So_00a9415c { int m_0, m_4, m_8; float m_12; int m_16; };
static inline short lh(unsigned short x) { return (x << 8) | (x >> 8); }
int f_00a9415c(int id, int k, int j, So_00a9415c* o) { Rs_00a9415c* r = stub_00a93b0c(id, "GetWaveSurroundInfo"); int z = 0; if (r && r->m_44 && k >= 0 && k <= r->m_48 - 1) { if (j >= 0 && j <= (int)le(r->m_44->v[k][0]) - 1) { Sm_00a9415c* s = (Sm_00a9415c*)(r->m_20 + le(r->m_44->v[k][1])) + j; if (o) { o->m_0 = s->m_0; o->m_4 = s->m_1; o->m_8 = lh(s->m_2); o->m_12 = lh(s->m_4) * (1.0f / 4096); o->m_16 = lh(s->m_6) >> 5; } z = 1; } } return z; }
// as ._Z10f_00a9415ciiiP11So_00a9415c 00a9415c
