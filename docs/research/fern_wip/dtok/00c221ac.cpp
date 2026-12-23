#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_000368d4(void*, int);
struct E { char p[36]; ~E() { fn_000368d4(this, 1); } };
struct Rt { virtual ~Rt() {} };
struct N : Rt { virtual ~N() {} char q[104]; };
struct Bs { virtual ~Bs() {} char q[12]; };
struct D : Bs { N n; E e; virtual ~D(); };
D::~D() {}
// as ._ZN1DD0Ev 00c221ac
// as ._ZN1DD1Ev 00c22248
