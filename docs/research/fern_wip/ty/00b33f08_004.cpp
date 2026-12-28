// flags: -O2
#include "wkc2.h"
struct Es { u32 m_0; int m_4; u8 m_8; };
struct Bq { u32 m_0; u32 m_4; Es* m_8; int m_12; u8 m_16; u32 m_20; };
struct Mu { char z[24]; }; struct Cv { char z[8]; };
struct Fq : Bq { u32 m_24, m_28; Mu m_32, m_56; Cv m_80, m_88; int m_96; u32 m_100; };
extern "C" { int fn_0105af08(Mu*, u64); int fn_0105af28(Mu*); int fn_0105af48(Cv*); int fn_0105b1c8(Mu*); void fn_00b2e380(u32, u32); u32 fn_00b2e4dc(u32, u32); void fn_00bcc1d0(const char*, ...); }
static inline u32 al(u32 v, const u32& a) { return (v + a - 1) & ~(a - 1); }
#define TR(c) if (!(c)) __asm__ volatile ("tw 31,1,1");
static void __attribute__((noinline)) stub_00b32aec(Fq*, u32) { __asm__ volatile ("" : : : "memory"); }
static inline void in(Bq* b, u32 mem, int sz, u32 n, u32 tot) { b->m_16 = 1; b->m_0 = n; b->m_12 = sz; b->m_4 = (u32)mem; b->m_8 = (Es*)mem; Es* s = (Es*)mem; u32 d = (u32)((char*)mem + al(n * 12, 128)); for (u32 i = 0; i < n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; } TR((u32)d <= (u32)mem + tot) }
static inline void i2(Bq* b, u32 sz, u32 n) { b->m_20 = n * al(sz, 128) + al(n * 12, 128); in(b, fn_00b2e4dc(al(b->m_20, 128), 128), sz, n, b->m_20); }
void f(Fq* b, u32 sz, u32 n) { i2(b, sz, n); stub_00b32aec(b, n); }
// as ._Z1fP2Fqjj 00b33f08
