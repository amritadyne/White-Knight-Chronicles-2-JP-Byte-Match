#include "wkc2.h"
struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;
struct Pl { Al* a; u32 m_4; u32* m_8; u32 m_12[4]; u32* m_28; u32 m_32, m_36; }; struct Lc { u32 m_0; u8 m_4; char z[295]; }; struct Da; typedef void (*Fp)(Da*); struct Vt { Fp f[8]; }; struct Da { const Vt* vt; char z[148]; char m_152[24]; char m_176[64]; void* m_240; int m_244; char y[68]; int m_316; int x; char w[4]; char m_328[40]; char m_368[24]; int m_392; char v[96]; Pl m_492; u32 pad; char m_536[40]; Lc m_576[8]; };
extern "C" { extern const Vt g_01365f98_; void fn_00adfefc(void*); void fn_00adf080(void*); void fn_00ae04ec(void*); void fn_00ab6ca0(void*, u32, u32); }
static inline void dp(Pl* q) { q->m_36 = 0; if (q->m_28 != q->m_8) q->a->v4(q->m_28, q->m_4, 0, 0); }
static inline void dp2(Pl* q) { q->m_36 = 0; if (q->m_8 != q->m_28) q->a->v4(q->m_28, q->m_4, 0, 0); }
static void __attribute__((noinline)) stub_00ac0860(Da*) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00ac076c(Da*) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00ac93f0(Da*) { __asm__ volatile ("" : : : "memory"); }
void f(Da* p) { p->vt = &g_01365f98_; stub_00ac0860(p); stub_00ac076c(p); p->vt->f[7](p); fn_00adfefc(p->m_536); dp(&p->m_492); fn_00adf080(p->m_368); fn_00adfefc(p->m_328); fn_00adfefc(p->m_176); fn_00ae04ec(p->m_152); stub_00ac93f0(p); fn_00ab6ca0(p, 0x10000100, 3); }
// as ._Z1fP2Da 00ac1718
