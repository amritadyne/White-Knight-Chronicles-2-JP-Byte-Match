#include "wkc2.h"
struct Al_00ac185c { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap_00ac185c { u32 a[2]; Al_00ac185c* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap_00ac185c g_0141c5d8_;
extern "C" { void fn_00adfefc(void*); void fn_00adf080(void*); void fn_00ae04ec(void*); void fn_00ab6ca0(void*, u32, u32); void fn_00ac93f0(void*); }
struct Rw_00ac185c { char z[24]; ~Rw_00ac185c() { fn_00ae04ec(this); } }; struct Lk_00ac185c { char z[40]; ~Lk_00ac185c() { fn_00adfefc(this); } }; struct Cn_00ac185c { char z[24]; ~Cn_00ac185c() { fn_00adf080(this); } };
struct Pl_00ac185c { Al_00ac185c* a; u32 m_4; u32* m_8; u32 m_12[4]; u32* m_28; u32 m_32, m_36; ~Pl_00ac185c() { m_36 = 0; if (m_28 != m_8) a->v4(m_28, m_4, 0, 0); } };
struct Bs_00ac185c { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8();  };
struct Zz_00ac185c { char z[148]; ~Zz_00ac185c() { fn_00ac93f0((char*)this - 4); } };
struct Da_00ac185c; extern "C" { static void __attribute__((noinline)) stub_00ac0860(Da_00ac185c*) { __asm__ volatile ("" : : : "memory"); } static void __attribute__((noinline)) stub_00ac076c(Da_00ac185c*) { __asm__ volatile ("" : : : "memory"); } }
struct Da_00ac185c : Bs_00ac185c { Zz_00ac185c m_4; Rw_00ac185c m_152; Lk_00ac185c m_176; char y[112]; Lk_00ac185c m_328; Cn_00ac185c m_368; char v[100]; Pl_00ac185c m_492; u32 pad; Lk_00ac185c m_536; virtual ~Da_00ac185c(); void tm() { stub_00ac0860(this); stub_00ac076c(this); a7(); } static void operator delete(void* p) { fn_00ab6ca0(p, 0x10000100, 3); } };
Da_00ac185c::~Da_00ac185c() { tm(); }
// as ._ZN11Da_00ac185cD1Ev 00ac185c
