#include "wkc2.h"
struct Pp { int a, b; };
struct Ws { int a, b, c, d; }; struct T14 { int a[14]; }; struct Gt { int m_0; void* m_4; void* m_8; int m_12; T14 m_16; int y0[2]; char m_80[548]; int m_628; }; extern "C" { extern Gt g_01533e90_; }
static void __attribute__((noinline)) stub_00a3cdec(u64*) { __asm__ volatile ("" : : : "memory"); }
static u32 __attribute__((noinline)) stub_00a3e0ac(void**, u64, int, Ws*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(void** p) { if (g_01533e90_.m_0) return 5; Ws w; __builtin_memset(&w, 0, 16); w.a = 3; u64 o; stub_00a3cdec(&o); u32 r = stub_00a3e0ac(&g_01533e90_.m_4, o, 0, &w); if (r) return r; g_01533e90_.m_0 = 1; g_01533e90_.m_8 = *p; return 0; }
// as ._Z1fPPv 00a3e1fc
