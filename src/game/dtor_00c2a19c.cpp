#include "wkc2_ref.h"

extern "C" void fn_01056694(void*);
struct Rt_00c2a19c { virtual ~Rt_00c2a19c() { fn_01056694(this); } };
struct Em_00c2a19c : Rt_00c2a19c { virtual ~Em_00c2a19c() {} };
struct D_00c2a19c : Em_00c2a19c { char p[40]; Res a, b, c; virtual ~D_00c2a19c(); };
D_00c2a19c::~D_00c2a19c() {}
// as ._ZN10D_00c2a19cD1Ev 00c2a19c
