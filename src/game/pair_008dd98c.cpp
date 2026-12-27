#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { void fn_00bc90e0(void*, int); void fn_00bc8b90(void*); void fn_00bc8ba0(void*); void fn_00bc8bb0(void*); extern void* g_013637b0[]; }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { char p[28]; ~E() { fn_00bc90e0(this, 1); } }; struct M { int a; ~M() { fn_00bc8b90(this); } }; struct Bb { void** v; ~Bb() { fn_00bc8bb0(this); } }; struct Ba : Bb { char p[268]; ~Ba() { v = g_013637b0; fn_00bc8ba0(this); } }; struct D_008dd98c : Ba { E e[3]; char q[12]; M m; ~D_008dd98c(); };
D_008dd98c::~D_008dd98c() {}
