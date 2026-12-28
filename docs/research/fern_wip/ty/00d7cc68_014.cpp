// flags: -O2
typedef unsigned int u32; typedef unsigned char u8;
extern "C" void fn_00d7cd3c();
extern "C" void fn_00d7cd84();
extern "C" void fn_00d7cdcc();
extern "C" void fn_00d7ce14();
extern "C" void fn_00d7ce5c();
extern "C" void fn_00d7cea4();
extern "C" void fn_00d7cef0();
extern "C" void fn_00d7cf44();
extern "C" void fn_00d7cf8c();
extern "C" void fn_00d7cff4();
struct Fu { void (*m_0)(); void (*m_4)(); void (*m_8)(); void (*m_12)(); void (*m_16)(); void (*m_20)(); void (*m_24)(); void (*m_28)(); void (*m_32)(); void (*m_36)(); void (*m_40)(); void (*m_44)(); u8 m_48, m_49, m_50; Fu() { m_49 = 0; m_50 = 0; } };
struct Dp { int rg(Fu& f, int a, int b) __asm__("fn_00d7ad00"); };
int f(Dp* d) { Fu o; o.m_0 = fn_00d7cff4; o.m_44 = fn_00d7cf8c; o.m_40 = 0; o.m_8 = 0; o.m_12 = fn_00d7cdcc; o.m_16 = fn_00d7cd84; o.m_20 = fn_00d7cd3c; o.m_28 = fn_00d7cea4; o.m_24 = fn_00d7cef0; o.m_36 = fn_00d7ce14; o.m_32 = fn_00d7ce5c; o.m_4 = fn_00d7cf44; o.m_48 = 1;  return d->rg(o, -1, -1); }
// as ._Z1fP2Dp 00d7cc68
