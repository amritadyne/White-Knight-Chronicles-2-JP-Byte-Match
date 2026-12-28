#include "wkc2.h"
extern "C" { void fn_00bccd00(void*); void fn_00bcccf0(void*); }
struct Q_00c49e20 { ~Q_00c49e20() __asm__("fn_0096a7cc"); u32 z[4]; }; struct L_00c49e20 { u32 z[98]; ~L_00c49e20() { fn_00bcccf0(this); } };
struct In_00c49e20 { u32 z[4]; Q_00c49e20 m_16; u32 y[272]; L_00c49e20 l; }; struct R_00c49e20 { virtual ~R_00c49e20() {} static void operator delete(void* p) __asm__("fn_00bc8190"); };
struct T_00c49e20_00c49e20 { static void operator delete(void* p) __asm__("fn_00bc8190"); u32 p4; In_00c49e20 m_8;  u32 m_1520[4]; virtual ~T_00c49e20_00c49e20(); };
T_00c49e20_00c49e20::~T_00c49e20_00c49e20() { fn_00bccd00(m_1520); }
// as ._ZN19T_00c49e20_00c49e20D0Ev 00c49e20
// as ._ZN19T_00c49e20_00c49e20D1Ev 00c49ef4
