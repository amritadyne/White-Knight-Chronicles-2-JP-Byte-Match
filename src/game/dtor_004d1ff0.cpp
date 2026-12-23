extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_004d0d60(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_004d0e3c(void* p0) { stub_any(); }
extern "C" void fn_004d090c(void*);
extern "C" void fn_004d08c8(void*);
struct Bs_004d1ff0 { Bs_004d1ff0() __asm__("fn_000c3844"); virtual ~Bs_004d1ff0() __asm__("fn_000c3960"); int x; };
struct M1_004d1ff0 { char p[3184]; M1_004d1ff0() { fn_004d090c(this); } ~M1_004d1ff0() { stub_004d0e3c(this); } };
struct M2_004d1ff0 { char p[32]; M2_004d1ff0() { fn_004d08c8(this); } ~M2_004d1ff0() { stub_004d0d60(this); } };
struct D_004d1ff0 : Bs_004d1ff0 { Res a, b; char z[16]; M1_004d1ff0 m; M2_004d1ff0 n; D_004d1ff0(); virtual ~D_004d1ff0(); };
D_004d1ff0::~D_004d1ff0() {}
// as ._ZN10D_004d1ff0D1Ev 004d1ff0
