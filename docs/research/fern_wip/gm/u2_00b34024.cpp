#include "wkc2.h"
static inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }
#define TR(c) if (!(c)) __asm__ volatile ("tw 31,1,1");
struct Mu; struct Cv;
extern "C" { int fn_0105af08(Mu*, u64); int fn_0105af28(Mu*); int fn_0105af48(Cv*); int fn_0105b1c8(Mu*); void fn_00b2e380(u32, u32); u32 fn_00b2e4dc(u32, u32); void fn_00bcc1d0(const char*, ...); }
struct Es { u32 m_0; int m_4; u8 m_8; };
struct Bq { int m_0; u32 m_4; Es* m_8; u32 m_12; u8 m_16; u32 m_20; Bq(u32 mem, u32 sz, u32 n, u32 tot); Bq(u32 sz, u32 n); void in(u32 mem, u32 sz, int n, u32 tot, bool o) { m_16 = o; m_4 = (u32)mem; m_8 = (Es*)mem; m_0 = n; m_12 = sz; Es* s = (Es*)mem; u32 q = (u32)((u32)((char*)mem + al(n * 12, 128))); for (int i = 0; i != n; i++, q = sz + q) { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; } TR((u32)q <= (u32)mem + tot) } ~Bq() { if (m_16) fn_00b2e380(m_4, m_20); } };
struct Mu { char z[24]; }; struct Cv { char z[8]; };
struct Fq : Bq { u32 m_24, m_28; Mu m_32, m_56; Cv m_80, m_88; int m_96; u32 m_100; Fq(u32 mem, u32 sz, u32 n, u32 tot); Fq(u32 sz, u32 n); };
static void __attribute__((noinline)) stub_00b32aec(Fq*, u32) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) st6(Fq*, int) __asm__(".stub_x6"); static void __attribute__((noinline)) st6(Fq*, int) { __asm__ volatile ("" : : : "memory"); }
static int __attribute__((noinline)) st7(Fq*, u32) __asm__(".stub_x7"); static int __attribute__((noinline)) st7(Fq*, u32) { __asm__ volatile ("" : : : "memory"); return 0; }
static inline void ii(Fq* p, int n) { stub_00b32aec(p, n); }
static inline void iu(Fq* p, u32 n) { stub_00b32aec(p, n); }
inline Bq::Bq(u32 mem, u32 sz, u32 n, u32 tot) { in(mem, sz, n, tot, 0); }
Fq::Fq(u32 mem, u32 sz, u32 n, u32 tot) : Bq(mem, sz, n, tot) { ii(this, n); }
// as ._ZN2FqC1Ejjjj 00b34024
