#include "wkc2.h"
extern "C" { void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); void fn_00a92520(); void fn_00a91634(); }
extern u32 g_0141b690_[1], g_01431570_[1];
struct Bm { char z0[12]; u32 m_12; short m_16, m_18; char m_20, m_21; signed char m_22; char m_23; int m_24; int m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60, m_64, m_68; void (*m_72)(int, int); int m_76, m_80, m_84; };
struct Gg { u32 z[2]; u32 m_8; u32 y[6]; Bm* m_36; int m_40; }; extern Gg g_01534a84_;
static Bm* __attribute__((noinline)) stub_00a799c0(int, const char*) { Bm* r; __asm__ volatile ("" : "=r"(r)); return r; }
static int __attribute__((noinline)) stub_00a79c40(int) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static void __attribute__((noinline)) stub_00a7a138(Bm*) { __asm__ volatile ("" : : : "memory"); }
#define MN(a,b) ((a)<(b)?(a):(b))
#define MX(a,b) ((a)>(b)?(a):(b))
#define CL(v,l,h) ((v)<(l)?(l):(v)>(h)?(h):(v))
int f(int id, int n) { Bm* p = stub_00a799c0(id, "DecBuf"); if (p) { if ((n < stub_00a79c40(id) ? n : stub_00a79c40(id)) < 0) n = 0; else n = (n < stub_00a79c40(id) ? n : stub_00a79c40(id)); if (n > 0) { fn_00a92520(); int w = p->m_60 + n; while (w >= p->m_44) w -= p->m_44; p->m_60 = w; p->m_64 -= n; fn_00a91634(); } stub_00a7a138(p); return n; } return 0; }
// as ._Z1fii 00a7a2f0
