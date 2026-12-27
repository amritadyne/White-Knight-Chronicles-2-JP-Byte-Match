#include "wkc2.h"
struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;
struct Fc { const void* vt; char z[268]; void* m_272; }; extern "C" { extern void* const g_01365ee8_[]; extern u8 g_0141c61c_; void fn_00ab6ca0(void*, u32, u32); }
static void __attribute__((noinline)) stub_00ab8b9c(Fc*, const char*) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00ab7904(Fc*) { __asm__ volatile ("" : : : "memory"); }
static inline void* q4() { return (void*)(u32)g_0141c61c_; }
static inline bool q5() { int v = g_0141c61c_; return v > 0; }
static inline bool q6() { return (int)g_0141c61c_ > 0; }
void f(Fc* p) { p->vt = g_01365ee8_; if (__builtin_expect(p->m_272 != 0, 1)) g_0141c5d8_.m_8->v4(p->m_272, 0x100c010c, 0, 0); { int v = g_0141c61c_ != 0; if (v <= 0) stub_00ab8b9c(p, "RAM cache"); } stub_00ab7904(p); fn_00ab6ca0(p, 0x10000100, 3); }
// as ._Z1fP2Fc 00ab8cd4
