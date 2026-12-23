extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt_0063a888 { virtual ~Rt_0063a888() {} };
extern "C" void __attribute__((noinline)) stub_0063a6f4(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0063a724(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0063a6ec(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0063a0f4(void* p0) { stub_any(); }
extern "C" void fn_00033100(void*);
struct M_0063a888 { char p[12]; int x; M_0063a888() { stub_0063a6f4(this); } ~M_0063a888() { stub_0063a724(this); } };
struct D_0063a888 : Rt_0063a888 { char p[32]; M_0063a888 m; char q[36]; int z; char r[260]; u32 a : 1, b : 31; D_0063a888(); virtual ~D_0063a888(); };
D_0063a888::D_0063a888() { z = 0; a = 0; stub_0063a6ec(&m); fn_00033100(&m.x); stub_0063a0f4(this); }
// as ._ZN10D_0063a888C1Ev 0063a888
