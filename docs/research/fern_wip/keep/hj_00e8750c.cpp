typedef unsigned int u32; typedef unsigned char u8;
extern "C" void fn_00e87050();
extern "C" void fn_00e870c8();
extern "C" void fn_00e87138();
extern "C" void fn_00e871c0();
extern "C" void fn_00e87250();
extern "C" void fn_00e87340();
extern "C" void fn_00e875c8();
extern "C" void fn_00e87b68();
struct Fu { void (*m_0)(); void (*m_4)(); void (*m_8)(); void (*m_12)(); void (*m_16)(); void (*m_20)(); void (*m_24)(); void (*m_28)(); void (*m_32)(); void (*m_36)(); void (*m_40)(); void (*m_44)(); u8 m_48, m_49, m_50; Fu() { m_49 = 0; m_50 = 0; } };
struct Dp { int rg(Fu& f, int a, int b) __asm__("fn_00d7ad00"); };
void f(Dp* d, int a, int b) { Fu o; o.m_0 = fn_00e87250; o.m_44 = fn_00e875c8; o.m_40 = fn_00e87340; o.m_8 = fn_00e87138; o.m_12 = fn_00e871c0; o.m_16 = fn_00e87050; o.m_20 = fn_00e870c8; o.m_24 = 0; o.m_28 = 0; o.m_32 = 0; o.m_36 = 0; o.m_4 = fn_00e87b68; o.m_48 = 1;  d->rg(o, a, b); }
// as ._Z1fP2Dpii 00e8750c
