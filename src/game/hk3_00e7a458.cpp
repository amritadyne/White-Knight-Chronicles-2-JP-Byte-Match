// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef unsigned int u32; typedef unsigned char u8;
extern "C" void fn_00e79fcc();
extern "C" void fn_00e79ff8();
extern "C" void fn_00e7a024();
extern "C" void fn_00e7a0c4();
extern "C" void fn_00e7a0f0();
extern "C" void fn_00e7a144();
extern "C" void fn_00e7a1f8();
struct Fu_00e7a458 { void (*m_0)(); void (*m_4)(); void (*m_8)(); void (*m_12)(); void (*m_16)(); void (*m_20)(); void (*m_24)(); void (*m_28)(); void (*m_32)(); void (*m_36)(); void (*m_40)(); void (*m_44)(); u8 m_48, m_49, m_50; Fu_00e7a458() { m_49 = 0; m_50 = 0; } };
struct Dp_00e7a458 { int rg(Fu_00e7a458& f, int a, int b) __asm__("fn_00d7ad00"); };
void f_00e7a458(Dp_00e7a458* d) { Fu_00e7a458 o; o.m_0 = fn_00e7a0f0; o.m_44 = fn_00e7a1f8; o.m_40 = 0; o.m_8 = 0; o.m_12 = 0; o.m_16 = 0; o.m_20 = 0; o.m_24 = fn_00e7a144; o.m_28 = fn_00e7a024; o.m_32 = fn_00e79ff8; o.m_36 = fn_00e79fcc; o.m_4 = fn_00e7a0c4; o.m_48 = 1;  d->rg(o, -1, 9); }
// as ._Z10f_00e7a458P11Dp_00e7a458 00e7a458
