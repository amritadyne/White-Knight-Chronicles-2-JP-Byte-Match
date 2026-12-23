extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt { virtual ~Rt() {} };
extern "C" void __attribute__((noinline)) stub_0063a6f4(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0063a724(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0063a6ec(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0063a0f4(void* p0) { stub_any(); }
extern "C" void fn_00033100(void*);
struct M { char p[12]; int x; M() { stub_0063a6f4(this); } ~M() { stub_0063a724(this); } };
struct D : Rt { char p[32]; M m; char q[36]; int z; char r[260]; u32 a : 1, b : 31; D(); virtual ~D(); };
D::D() { z = 0; a = 0; stub_0063a6ec(&m); fn_00033100(&m.x); stub_0063a0f4(this); }
// as ._ZN1DC1Ev 0063a888
