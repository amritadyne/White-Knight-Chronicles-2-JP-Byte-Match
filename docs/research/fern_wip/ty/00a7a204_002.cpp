// flags: -O2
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
static inline void set(Bm* p, void (*cb)(int, int), int a, int n, int b) { fn_00a92520(); p->m_84 = n; p->m_72 = cb; p->m_76 = b; p->m_80 = a; fn_00a91634(); }
void f(int id, void (*cb)(int, int), int a, int n, int b) { Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { n = MN(n, p->m_44); set(p, cb, a, MX(n, 0), b); stub_00a7a138(p); } }
// as ._Z1fiPFviiEiii 00a7a204
