#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs { virtual ~Bs() __asm__("fn_000bf80c"); };
struct M : Bs { virtual ~M() { fn_000bf800(this); } char p[268]; };
struct N { ~N() __asm__("fn_00032978"); char x[176]; };
struct I { ~I() __asm__("fn_0013ab14"); char x[56]; };
struct E { char a[8]; I i; };
struct D { M m; N n, o; char z[36072]; E e[768]; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00139864
