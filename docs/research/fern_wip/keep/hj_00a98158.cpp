#include "wkc2.h"
typedef long long s64;
struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };
static inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
static inline void ini(Nd* s) { s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1; }
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Sq : Nd { void* m_16; Nd m_20; int m_36, m_40, m_44; }; struct Tk : Nd { char z16[8]; short m_24, m_26, m_28; char z30[34]; int m_64, m_68, m_72, m_76; char z80[5]; u8 m_85; }; struct Gq { int z0; Nd m_4; Nd m_20; Sq* m_36; int m_40; Nd m_44; int z60, z64, m_68; }; extern Gq g_01538acc_; extern "C" { void fn_00a7a920(int); void fn_00a844d4(int); void fn_00a94c20(int); }
static void __attribute__((noinline)) stub_00a97ef0(Tk*) { __asm__ volatile ("" : : : "memory"); }
int f(Tk* s, int k, int v) { if (k == -1) { s->m_85 = 1; return 1; } if (k == -2) { s->m_72 = v; s->m_76 = 0; return 1; } if (k < 0 || k > s->m_68 - 1) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxseq.c", 1156, "out of range jump (%d)\n", k); return 1; } s->m_72 = s->m_64 + k; return 0; }
// as ._Z1fP2Tkii 00a98158
