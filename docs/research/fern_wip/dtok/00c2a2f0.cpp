#include "wkc2_ref.h"

extern "C" void fn_01056694(void*);
extern "C" void fn_010566a4(void*, u32);
struct Rt { virtual ~Rt() { fn_01056694(this); } };
struct Em : Rt { virtual ~Em() {} };
struct D : Em { char p[40]; Res a, b, c; virtual ~D(); void operator delete(void* p, __SIZE_TYPE__ n) { fn_010566a4(p, n); } };
D::~D() {}
// as ._ZN1DD0Ev 00c2a2f0
