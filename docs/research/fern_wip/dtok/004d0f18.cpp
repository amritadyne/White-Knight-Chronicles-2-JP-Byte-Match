#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void fn_00bc3740(void*);
struct Ptr { void* p; ~Ptr() { if (p) { fn_00bc3740(p); p = 0; } } };
struct M1 { char p[3184]; ~M1() __asm__("stub_004d0e3c"); };
__attribute__((noinline)) M1::~M1() { stub_any(); }
struct M2 { char p[32]; ~M2() __asm__("stub_004d0d60"); };
__attribute__((noinline)) M2::~M2() { stub_any(); }
struct Bs { virtual ~Bs() __asm__("fn_000c3960"); char q[4]; };
struct D : Bs { Ptr a, b; char z[16]; M1 m; M2 n; virtual ~D(); };
D::~D() {}
// as ._ZN1DD0Ev 004d0f18
