#include "wkc2_ref.h"

extern "C" void fn_01056694(void*);
struct Rt { virtual ~Rt() { fn_01056694(this); } };
struct Em : Rt { virtual ~Em() {} };
struct D : Em { char p[40]; Res a, b, c; virtual ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00c2a19c
