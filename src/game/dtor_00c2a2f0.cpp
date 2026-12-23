#include "wkc2_ref.h"

extern "C" void fn_01056694(void*);
extern "C" void fn_010566a4(void*, u32);
struct Rt_00c2a2f0 { virtual ~Rt_00c2a2f0() { fn_01056694(this); } };
struct Em_00c2a2f0 : Rt_00c2a2f0 { virtual ~Em_00c2a2f0() {} };
struct D_00c2a2f0 : Em_00c2a2f0 { char p[40]; Res a, b, c; virtual ~D_00c2a2f0(); void operator delete(void* p, __SIZE_TYPE__ n) { fn_010566a4(p, n); } };
D_00c2a2f0::~D_00c2a2f0() {}
// as ._ZN10D_00c2a2f0D0Ev 00c2a2f0
