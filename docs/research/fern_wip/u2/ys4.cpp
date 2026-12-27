#include "wkc2.h"
struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;
extern "C" { void fn_00adfefc(void*); void fn_00adf080(void*); void fn_00ae04ec(void*); void fn_00ab6ca0(void*, u32, u32); void fn_00ac93f0(void*); }
struct Rw { char z[24]; ~Rw() { fn_00ae04ec(this); } }; struct Lk { char z[40]; ~Lk() { fn_00adfefc(this); } }; struct Cn { char z[24]; ~Cn() { fn_00adf080(this); } };
struct Pl { Al* a; u32 m_4; u32* m_8; u32 m_12[4]; u32* m_28; u32 m_32, m_36; ~Pl() { m_36 = 0; if (m_28 != m_8) a->v4(m_28, m_4, 0, 0); } };
struct Bs { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8();  char z[148]; virtual ~Bs(); };
__attribute__((noinline)) Bs::~Bs() { __asm__ volatile ("" : : : "memory"); }
struct Da; extern "C" { static void __attribute__((noinline)) stub_00ac0860(Da*) { __asm__ volatile ("" : : : "memory"); } static void __attribute__((noinline)) stub_00ac076c(Da*) { __asm__ volatile ("" : : : "memory"); } }
struct Da : Bs { Rw m_152; Lk m_176; char y[112]; Lk m_328; Cn m_368; char v[100]; Pl m_492; u32 pad; Lk m_536; virtual ~Da(); void tm() { stub_00ac0860(this); stub_00ac076c(this); a7(); } static void operator delete(void* p) { fn_00ab6ca0(p, 0x10000100, 3); } };
Da::~Da() { tm(); }
// as ._ZN2DaD2Ev 00ac15ec
// as ._ZN2DaD0Ev 00ac1718
// as ._ZN2DaD1Ev 00ac185c
