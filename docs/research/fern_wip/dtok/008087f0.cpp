#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void fn_0080e9cc(void*);
extern "C" void __attribute__((noinline)) stub_00805ecc(void* p0) { stub_any(); }
struct E { char p[24]; void f() { fn_0080e9cc(this); } ~E() { f(); } };
struct Bs { virtual ~Bs() {} char q[11436]; };
struct D : Bs { E e[32]; virtual ~D(); };
D::~D() { stub_00805ecc(this); }
// as ._ZN1DD0Ev 008087f0
// as ._ZN1DD1Ev 008088cc
