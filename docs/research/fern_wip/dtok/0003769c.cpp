#include "wkc2_ref.h"

extern "C" void fn_00032870(void*);
extern "C" void fn_0105b1c8(void*);
struct Rt { virtual ~Rt() {} };
struct D : Rt { void* m; int x; virtual ~D(); };
D::~D() { if (m) { fn_00032870(m); m = 0; fn_0105b1c8(&x); } }
// as ._ZN1DD0Ev 0003769c
