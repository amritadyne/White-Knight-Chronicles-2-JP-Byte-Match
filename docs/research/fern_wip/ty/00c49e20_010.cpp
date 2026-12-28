// flags: -O2
#include "wkc2.h"
extern "C" { void fn_00bccd00(void*); void fn_00bcccf0(void*); }
struct Q { ~Q() __asm__("fn_0096a7cc"); u32 z[4]; }; struct L { u32 z[98]; ~L() { fn_00bcccf0(this); } };
struct In { u32 z[4]; Q m_16; u32 y[272]; L l; }; struct R { virtual ~R() {} static void operator delete(void* p) __asm__("fn_00bc8190"); };
struct T_00c49e20 { static void operator delete(void* p) __asm__("fn_00bc8190"); In m_8;  u32 m_1520[4]; virtual ~T_00c49e20(); };
T_00c49e20::~T_00c49e20() { fn_00bccd00(m_1520); }
