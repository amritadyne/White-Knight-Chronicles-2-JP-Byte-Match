#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Tb_00a96fd8 { u32 a[2]; u32 v[1]; }; struct T2_00a96fd8 { u32 a[2]; u32 v[1][2]; }; struct E5_00a96fd8 { u32 m_0, m_4, m_8; }; struct T5_00a96fd8 { u32 a[2]; E5_00a96fd8 v[1]; }; struct Rs_00a96fd8 { u32 z0[5]; char* m_20; u32 z24; T2_00a96fd8* m_28; int m_32; Tb_00a96fd8* m_36; T2_00a96fd8* m_40; T2_00a96fd8* m_44; int m_48; Tb_00a96fd8* m_52; int m_56; T2_00a96fd8* m_60; int m_64; u32 z68[3]; Tb_00a96fd8* m_80; int m_84; u32 z88[2]; T5_00a96fd8* m_96; int m_100; T5_00a96fd8* m_104; int m_108; u32 z112[29]; int m_x; u32 q[50]; };
extern "C" { static Rs_00a96fd8* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Rs_00a96fd8* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern u8 g_012043a0_[];
static inline const char* at(char* b, u32 v) { u32 o = le(v); if (v == 0) return ""; return b + o; }
const char* f_00a96fd8(int id, int k) { Rs_00a96fd8* r = stub_00a93b0c(id, "FindBusParam"); if (!r) return 0; if (!r->m_96 || k < 0 || k > r->m_100 - 1) return 0; E5_00a96fd8* e = &r->m_96->v[k]; u32 v = e->m_8; char* b = r->m_20; u32 o = le(v); if (v == 0) return ""; return (const char*)(o + (u32)b); }
// as ._Z10f_00a96fd8ii 00a96fd8
