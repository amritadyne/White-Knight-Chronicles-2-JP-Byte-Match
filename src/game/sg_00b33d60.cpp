#include "wkc2.h"
static inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }
#define TR(c) if (!(c)) __asm__ volatile ("tw 31,1,1");
struct Mu_00b33d60; struct Cv_00b33d60;
extern "C" { int fn_0105af08(Mu_00b33d60*, u64); int fn_0105af28(Mu_00b33d60*); int fn_0105af48(Cv_00b33d60*); int fn_0105b1c8(Mu_00b33d60*); void fn_00b2e380(u32, u32); u32 fn_00b2e4dc(u32, u32); void fn_00bcc1d0(const char*, ...); }
struct Es_00b33d60 { u32 m_0; int m_4; u8 m_8; };
struct stub_Bq_00b33d60 { int m_0; u32 m_4; Es_00b33d60* m_8; u32 m_12; u8 m_16; u32 m_20; stub_Bq_00b33d60(u32 mem, u32 sz, u32 n, u32 tot); stub_Bq_00b33d60(u32 sz, u32 n); void in(u32 mem, u32 sz, int n, u32 tot, bool o) { m_16 = o; m_0 = n; m_4 = (u32)mem; m_12 = sz; m_8 = (Es_00b33d60*)mem; Es_00b33d60* s = (Es_00b33d60*)mem; u32 q = (u32)((u32)((char*)mem + al(n * 12, 128))); for (int i = 0; i != n; i++, q = sz + q) { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; } TR((u32)q <= (u32)mem + tot) } ~stub_Bq_00b33d60() { if (m_16) fn_00b2e380(m_4, m_20); } };
struct Mu_00b33d60 { char z[24]; }; struct Cv_00b33d60 { char z[8]; };
struct Fq_00b33d60 : stub_Bq_00b33d60 { u32 m_24, m_28; Mu_00b33d60 m_32, m_56; Cv_00b33d60 m_80, m_88; int m_96; u32 m_100; Fq_00b33d60(u32 mem, u32 sz, u32 n, u32 tot); Fq_00b33d60(u32 sz, u32 n); };
extern "C" { static void __attribute__((noinline)) stub_00b32aec(Fq_00b33d60*, u32) { __asm__ volatile ("" : : : "memory"); } }
static void __attribute__((noinline)) st6(Fq_00b33d60*, int) __asm__(".stub_x6"); static void __attribute__((noinline)) st6(Fq_00b33d60*, int) { __asm__ volatile ("" : : : "memory"); }
static int __attribute__((noinline)) st7(Fq_00b33d60*, u32) __asm__(".stub_x7"); static int __attribute__((noinline)) st7(Fq_00b33d60*, u32) { __asm__ volatile ("" : : : "memory"); return 0; }
static inline void ii(Fq_00b33d60* p, int n) { stub_00b32aec(p, n); }
static inline void iu(Fq_00b33d60* p, u32 n) { stub_00b32aec(p, n); }
inline stub_Bq_00b33d60::stub_Bq_00b33d60(u32 mem, u32 sz, u32 n, u32 tot) { in(mem, sz, n, tot, 0); }
void f_00b33d60(stub_Bq_00b33d60* b, u32 mem, u32 sz, u32 n, u32 tot) { b->in(mem, sz, n, tot, 0); }
// as ._Z10f_00b33d60P16stub_Bq_00b33d60jjjj 00b33d60
