#include "wkc2_ref.h"

extern "C" void fn_00032870(void*);
extern "C" void fn_0105b1c8(void*);
struct Rt_0003769c { virtual ~Rt_0003769c() {} };
struct D_0003769c : Rt_0003769c { void* m; int x; virtual ~D_0003769c(); };
D_0003769c::~D_0003769c() { if (m) { fn_00032870(m); m = 0; fn_0105b1c8(&x); } }
// as ._ZN10D_0003769cD0Ev 0003769c
