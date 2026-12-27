#include "wkc2.h"
typedef long long s64;
struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };
static inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
static inline void ini(Nd* s) { s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1; }
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Sq : Nd { void* m_16; Nd m_20; float m_36, m_40, m_44; }; struct Tk : Nd { char z16[8]; short m_24, m_26, m_28; char z30[34]; int m_64, m_68, m_72, m_76; char z80[5]; u8 m_85; }; struct Gq { int z0; Nd m_4; Nd m_20; Sq* m_36; int m_40; Nd m_44; int z60, z64, m_68; }; extern Gq g_01538acc_; extern "C" { void fn_00a7a920(int); void fn_00a844d4(int); void fn_00a94c20(int); }
extern "C" { int fn_00a79c40(int); int fn_00a79c78(int); }
static int __attribute__((noinline)) stub_00a99098(void*, Tk*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a9a2cc(void*, Tk*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(void* s, Tk* t, int n) { while (!t->m_85 && t->m_76 <= 0 && fn_00a79c40(t->m_28) > 0) { if (!stub_00a99098(s, t, 0)) return; } if (fn_00a79c78(t->m_28)) { t->m_85 = 1; return; } if (t->m_76 > 0) t->m_76 -= n; }
// as ._Z1fPvP2Tki 00a99b94
