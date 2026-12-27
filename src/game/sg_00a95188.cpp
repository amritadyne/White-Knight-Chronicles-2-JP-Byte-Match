#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Tb_00a95188 { u32 a[2]; u32 v[1]; }; struct T2_00a95188 { u32 a[2]; u32 v[1][2]; }; struct E5_00a95188 { u32 m_0, m_4, m_8; }; struct T5_00a95188 { u32 a[4]; E5_00a95188 v[1]; }; struct Rs_00a95188 { u32 z0[5]; char* m_20; u32 z24; T2_00a95188* m_28; int m_32; Tb_00a95188* m_36; T2_00a95188* m_40; T2_00a95188* m_44; int m_48; Tb_00a95188* m_52; int m_56; T2_00a95188* m_60; int m_64; u32 z68[3]; Tb_00a95188* m_80; int m_84; u32 z88[2]; T5_00a95188* m_96; int m_100; T5_00a95188* m_104; int m_108; u32 z112[29]; int m_x; u32 q[50]; };
extern "C" { static Rs_00a95188* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Rs_00a95188* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
struct E8_00a95188 { u32 m_0, m_4; }; struct S1_00a95188 { u32 a, m_4; u32 m_8[1]; };
char* f_00a95188(int id, int k, int j) { Rs_00a95188* r = stub_00a93b0c(id, "FindSeq"); if (!r) return 0; if (!r->m_52 || k < 0 || k > r->m_56 - 1) return 0; int o = le(r->m_52->v[k]); if (o == 0) return 0; char* b = r->m_20; if (j < 0) return 0; S1_00a95188* s = (S1_00a95188*)(b + o); if (j > (int)le(s->m_4) - 1) return 0; int q = le(s->m_8[j]); if (q == 0) return 0; return b + q; }
// as ._Z10f_00a95188iii 00a95188
