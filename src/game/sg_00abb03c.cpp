#include "wkc2.h"
struct Al_00abb03c { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap_00abb03c { u32 a[2]; Al_00abb03c* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap_00abb03c g_0141c5d8_;
struct Ba_00abb03c; struct Fc_00abb03c { const void* vt; char z[280]; void* m_284; char y[260]; void* m_548; void* m_552; char m_556[4]; char m_560[40]; void* m_600; void* m_604; }; extern "C" { extern void* const g_01365e90_[]; extern u8 g_0141c61c_; void fn_00ab6ca0(void*, u32, u32); void fn_00aca6b4(Ba_00abb03c*, s64); void fn_00adfefc(void*); }
extern "C" { static void __attribute__((noinline)) stub_00ab8b9c(Fc_00abb03c*, const char*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00ab7904(Fc_00abb03c*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" Ba_00abb03c* fn_00ad404c(void*, int, void*);
static inline void* q4() { return (void*)(u32)g_0141c61c_; }
static inline bool q5() { int v = g_0141c61c_; return v > 0; }
static inline bool q6() { return (int)g_0141c61c_ > 0; }
void f_00abb03c(Fc_00abb03c* p) { p->vt = g_01365e90_; if (__builtin_expect(p->m_600 != 0, 1)) { g_0141c5d8_.m_8->v4(p->m_600, 0x100d010c, 0, 0); p->m_600 = 0; } if (__builtin_expect(p->m_604 != 0, 1)) { g_0141c5d8_.m_8->v4(p->m_604, 0x100d010c, 0, 0); p->m_604 = 0; } if (__builtin_expect(p->m_552 != 0, 1)) { fn_00aca6b4(fn_00ad404c(p->m_284, 0, p->m_552), 0); p->m_552 = 0; } if (__builtin_expect(p->m_548 != 0, 1)) { fn_00aca6b4(fn_00ad404c(p->m_284, 0, p->m_548), 0); p->m_548 = 0; } { int v = g_0141c61c_ != 0; if (v <= 0) stub_00ab8b9c(p, "Scheduler cache"); } fn_00adfefc(p->m_560); stub_00ab7904(p); fn_00ab6ca0(p, 0x10000100, 3); }
// as ._Z10f_00abb03cP11Fc_00abb03c 00abb03c
