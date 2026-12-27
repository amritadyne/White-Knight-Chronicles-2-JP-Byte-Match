#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Fh_00ab4bac { int m_0; u8 m_4, m_5, m_6, m_7, m_8, m_9, m_10, m_11; int m_12, m_16; char z[540]; s64 m_560; char y[44]; int m_612, m_616, m_620, m_624, m_628, m_632; char x[20]; s64 m_656; int m_664, m_668, m_672, m_676; }; struct Gg_00ab4bac { int m_0; Fh_00ab4bac* m_4; int m_8; }; extern "C" { extern Gg_00ab4bac g_0153d1d0_; static int __attribute__((noinline)) stub_00ab404c(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static s64 __attribute__((noinline)) stub_00ab1598(Fh_00ab4bac*) { s64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
static inline Fh_00ab4bac* gt(int k) { if (k >= 0 && k <= g_0153d1d0_.m_8 - 1) { Fh_00ab4bac* p = &g_0153d1d0_.m_4[k]; if (p->m_4 && p->m_7 != 1) return p; } if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\n", g_014324b0_[0], "SeekEx", k); return 0; }
static inline s64 mn(s64 a, s64 b) { return a > b ? b : a; }
static inline s64 mn2(s64 a, s64 b) { if (a > b) return b; return a; }
static inline s64 mn3(s64 a, s64 b) { return a < b ? a : b; }
s64 f_00ab4bac(int k, s64 o, int w, int m) { Fh_00ab4bac* p = gt(k); if (!p) return -1; if (!(m & 0x10000)) stub_00ab404c(k, 1); switch (w) { case 0: p->m_560 = o; break; case 1: p->m_560 += o; break; case 2: p->m_560 = stub_00ab1598(p) - o; break; } p->m_560 = p->m_560 < 0 ? 0 : p->m_560; if (p->m_12 & 32) { p->m_560 = mn(p->m_560, stub_00ab1598(p)); } return p->m_560; }
// as ._Z10f_00ab4bacixii 00ab4bac
