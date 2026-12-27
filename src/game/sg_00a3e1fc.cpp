#include "wkc2.h"
struct Pp_00a3e1fc { int a, b; };
struct Ws_00a3e1fc { int a, b, c, d; }; struct T14_00a3e1fc { int a[14]; }; struct Gt_00a3e1fc { int m_0; void* m_4; void* m_8; int m_12; T14_00a3e1fc m_16; int y0[2]; char m_80[548]; int m_628; }; extern "C" { extern Gt_00a3e1fc g_01533e90_; }
extern "C" { static void __attribute__((noinline)) stub_00a3cdec(u64*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static u32 __attribute__((noinline)) stub_00a3e0ac(void**, u64, int, Ws_00a3e1fc*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3e1fc(void** p) { if (g_01533e90_.m_0) return 5; Ws_00a3e1fc w; __builtin_memset(&w, 0, 16); w.a = 3; u64 o; stub_00a3cdec(&o); u32 r = stub_00a3e0ac(&g_01533e90_.m_4, o, 0, &w); if (r) return r; g_01533e90_.m_0 = 1; g_01533e90_.m_8 = *p; return 0; }
// as ._Z10f_00a3e1fcPPv 00a3e1fc
