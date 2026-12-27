#include "wkc2.h"
struct Es_00b3270c { u32 m_0; int m_4; u8 m_8; };
struct Bq_00b3270c { u32 m_0; u32 m_4; Es_00b3270c* m_8; u32 m_12; u8 m_16; u32 m_20; };
struct Mu_00b3270c { char z[24]; }; struct Cv_00b3270c { char z[8]; };
struct Fq_00b3270c : Bq_00b3270c { u32 m_24, m_28; Mu_00b3270c m_32, m_56; Cv_00b3270c m_80, m_88; int m_96; u32 m_100; };
extern "C" { int fn_0105af08(Mu_00b3270c*, u64); int fn_0105af28(Mu_00b3270c*); int fn_0105af48(Cv_00b3270c*); int fn_0105b1c8(Mu_00b3270c*); void fn_00b2e380(u32, u32); u32 fn_00b2e4dc(u32, u32); void fn_00bcc1d0(const char*, ...); }
static inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }
#define TR(c) if (!(c)) __asm__ volatile ("tw 31,1,1");
extern "C" { static void __attribute__((noinline)) stub_00b32aec(Fq_00b3270c*, u32) { __asm__ volatile ("" : : : "memory"); } }
void f_00b3270c(Bq_00b3270c* b, u32 mem, u32 sz, int n, u32 tot) { b->m_0 = n; b->m_12 = sz; b->m_4 = (u32)mem; b->m_8 = (Es_00b3270c*)mem; Es_00b3270c* s = (Es_00b3270c*)mem; u32 d = (u32)((char*)mem + al((n << 4) - (n << 2), 128)); for (int i = 0; i != n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; } TR((u32)d <= (u32)mem + tot) }
// as ._Z10f_00b3270cP11Bq_00b3270cjjij 00b3270c
