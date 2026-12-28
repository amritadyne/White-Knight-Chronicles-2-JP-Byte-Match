// flags: -O2
#include "wkc2.h"
typedef long long s64; struct Fh { u32 m_0; u8 m_4, m_5, m_6, m_7, m_8, m_9, m_10, m_11; u32 z; int m_16; int m_20, m_24, m_28; char m_32[528]; s64 m_560; void* m_568; int z572; s64 m_576, m_584; char z592[16]; u32 m_608; int m_612, m_616; char z620[8]; int m_628; int m_632; int z636[5]; s64 m_656; char y[16]; }; struct Gf { u32 a; Fh* m_4; int m_8; }; extern Gf g_0153d1d0_; extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern const char* const g_014324b0_[]; extern "C" int fn_00ab5c10(u32, const char*, int, const char*, ...);
static inline Fh* fh(int h, const char* n) { if (h >= 0 && h <= g_0153d1d0_.m_8 - 1) { Fh* s = &g_0153d1d0_.m_4[h]; u32 h__ = (u32)s; if (((Fh*)h__)->m_4 != 0 && ((Fh*)h__)->m_7 != 1) return s; } if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\n", g_014324b0_[0], n, h); return 0; }
static void __attribute__((noinline)) stub_00ab3540(int) { __asm__ volatile ("" : : : "memory"); }
static int __attribute__((noinline)) stub_00ab2bcc(Fh*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00ab2160(Fh*, void*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(int h) { Fh* s = fh(h, "StrGetLinearLeft"); int r = -1; if (s) { r = s->m_612 - s->m_628 <= s->m_616 ? s->m_612 - s->m_628 : s->m_616; stub_00ab3540(h); } return r; }
// as ._Z1fi 00ab3594
