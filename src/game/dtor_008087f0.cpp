#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void fn_0080e9cc(void*);
extern "C" void __attribute__((noinline)) stub_00805ecc(void* p0) { stub_any(); }
struct E_008087f0 { char p[24]; void f() { fn_0080e9cc(this); } ~E_008087f0() { f(); } };
struct Bs_008087f0 { virtual ~Bs_008087f0() {} char q[11436]; };
struct D_008087f0 : Bs_008087f0 { E_008087f0 e[32]; virtual ~D_008087f0(); };
D_008087f0::~D_008087f0() { stub_00805ecc(this); }
// as ._ZN10D_008087f0D0Ev 008087f0
// as ._ZN10D_008087f0D10E_008087f0v 008088cc
