#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
struct Bs { virtual ~Bs() __asm__("fn_000bf80c"); };
struct M : Bs { virtual ~M() { fn_000bf800(this); } char p[268]; };
struct N { ~N() __asm__("fn_0004694c"); char x[4008]; };
struct E { ~E() { fn_000368d4(this, 1); } char x[28]; };
struct D { M m; N n; E e[3]; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 0080e7bc
