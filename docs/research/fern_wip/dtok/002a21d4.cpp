extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs { virtual ~Bs() __asm__("fn_000bf80c"); };
struct M : Bs { virtual ~M() { fn_000bf800(this); } char p[268]; };
extern "C" void stub_any();
struct E0 { ~E0() __asm__("stub_00294508"); char p[5648]; };
__attribute__((noinline)) E0::~E0() { stub_any(); }
struct E : E0 {};
struct A { ~A() __asm__("fn_0028bfb0"); int x; };
struct B { ~B() __asm__("fn_00bc6050"); char x[56]; };
struct C { ~C() __asm__("fn_004dbb94"); int x; };
struct Ar { E e[40]; };
struct D { M m; Ar e; char w[65012]; A a; B b; C c; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 002a21d4
