// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef unsigned int u32; typedef unsigned char u8;
extern "C" void fn_00e73fb0();
extern "C" void fn_00e73fdc();
extern "C" void fn_00e74008();
extern "C" void fn_00e740a8();
extern "C" void fn_00e74868();
extern "C" void fn_00e7a0c4();
extern "C" void fn_00e7a0f0();
struct Fu_00e741a4 { void (*m_0)(); void (*m_4)(); void (*m_8)(); void (*m_12)(); void (*m_16)(); void (*m_20)(); void (*m_24)(); void (*m_28)(); void (*m_32)(); void (*m_36)(); void (*m_40)(); void (*m_44)(); u8 m_48, m_49, m_50; Fu_00e741a4() { m_49 = 0; m_50 = 0; } };
struct Dp_00e741a4 { int rg(Fu_00e741a4& f, int a, int b) __asm__("fn_00d7ad00"); };
void f_00e741a4(Dp_00e741a4* d) { Fu_00e741a4 o; o.m_0 = fn_00e7a0f0; o.m_44 = fn_00e74868; o.m_40 = 0; o.m_8 = 0; o.m_12 = 0; o.m_16 = 0; o.m_20 = 0; o.m_24 = fn_00e740a8; o.m_28 = fn_00e74008; o.m_32 = fn_00e73fdc; o.m_36 = fn_00e73fb0; o.m_4 = fn_00e7a0c4; o.m_48 = 1;  d->rg(o, -1, 8); }
// as ._Z10f_00e741a4P11Dp_00e741a4 00e741a4
