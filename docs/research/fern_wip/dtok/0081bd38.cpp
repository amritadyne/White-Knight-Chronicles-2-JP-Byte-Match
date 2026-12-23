#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs { virtual ~Bs() __asm__("fn_000bf80c"); };
struct M : Bs { virtual ~M() { fn_000bf800(this); } char p[272]; };
struct N { ~N() __asm__("fn_0004694c"); int x; };
struct D { int a; M m; N n; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 0081bd38
