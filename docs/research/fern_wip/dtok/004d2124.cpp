extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_004d0d60(void*);
extern "C" void __attribute__((noinline)) stub_004d0e3c(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_004d090c(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_004d08c8(void* p0) { stub_any(); }
struct Bs { Bs() __asm__("fn_000c3844"); virtual ~Bs() __asm__("fn_000c3960"); int x; };
struct M1 { char p[3184]; M1() { stub_004d090c(this); } ~M1() { stub_004d0e3c(this); } };
struct M2 { char p[32]; M2() { stub_004d08c8(this); } ~M2() { fn_004d0d60(this); } };
struct D : Bs { Res a, b; char z[16]; M1 m; M2 n; D(); virtual ~D(); };
D::D() {}
// as ._ZN1DC1Ev 004d2124
