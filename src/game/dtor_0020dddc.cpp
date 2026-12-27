extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
struct Ph_0020dddc { void** p; Ph_0020dddc(const Ph_0020dddc& o) : p(o.p) { if (p) fn_00032e9c(*p); } Ph_0020dddc(void** q) : p(q) { if (p) fn_00032e9c(*p); } ~Ph_0020dddc() { if (p) { fn_00032f00(*p); p = 0; } } };
struct Pe0_0020dddc { ~Pe0_0020dddc() {} };
struct Pg_0020dddc : Pe0_0020dddc { void** p; ~Pg_0020dddc() { if (p) { fn_00032f00(*p); p = 0; } } };
struct Pf0_0020dddc { void** p; ~Pf0_0020dddc() { if (p) { fn_00032f00(*p); p = 0; } } };
struct Pf_0020dddc : Pf0_0020dddc {};
struct Ph2_0020dddc : Pf0_0020dddc { ~Ph2_0020dddc() {} };
struct Pe_0020dddc { void** p; ~Pe_0020dddc() { if (p) { fn_00032f00(*p); p = 0; } } };
extern "C" void __attribute__((noinline)) stub_0020ba30(void*) { stub_any();  }
struct stub_stub_A_0020dddc { int x[3]; ~stub_stub_A_0020dddc() __asm__("stub_00207ed4a"); };
struct stub_stub_B_0020dddc { int x[3]; ~stub_stub_B_0020dddc() __asm__("stub_00207ed4"); };
__attribute__((noinline)) stub_stub_A_0020dddc::~stub_stub_A_0020dddc() { stub_any(); }
__attribute__((noinline)) stub_stub_B_0020dddc::~stub_stub_B_0020dddc() { stub_any(); }
struct D_0020dddc { int v[2]; stub_stub_A_0020dddc x; stub_stub_B_0020dddc y; Pe_0020dddc g; char q[8]; Pe_0020dddc a[16]; int n; ~D_0020dddc(); };
D_0020dddc::~D_0020dddc() { stub_0020ba30(this); }
// as ._ZN10D_0020dddcD1Ev 0020dddc
