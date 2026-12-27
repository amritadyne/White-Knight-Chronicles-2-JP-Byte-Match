extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
struct Ph_0020df70 { void** p; Ph_0020df70(const Ph_0020df70& o) : p(o.p) { if (p) fn_00032e9c(*p); } Ph_0020df70(void** q) : p(q) { if (p) fn_00032e9c(*p); } ~Ph_0020df70() { if (p) { fn_00032f00(*p); p = 0; } } };
struct Pe0_0020df70 { ~Pe0_0020df70() {} };
struct Pg_0020df70 : Pe0_0020df70 { void** p; ~Pg_0020df70() { if (p) { fn_00032f00(*p); p = 0; } } };
struct Pf0_0020df70 { void** p; ~Pf0_0020df70() { if (p) { fn_00032f00(*p); p = 0; } } };
struct Pf_0020df70 : Pf0_0020df70 {};
struct Ph2_0020df70 : Pf0_0020df70 { ~Ph2_0020df70() {} };
struct Pe_0020df70 { void** p; ~Pe_0020df70() { if (p) { fn_00032f00(*p); p = 0; } } };
extern "C" void __attribute__((noinline)) stub_0020ba30(void*) { stub_any();  }
struct stub_stub_A_0020df70 { int x[3]; ~stub_stub_A_0020df70() __asm__("stub_00207ed4a"); };
struct stub_stub_B_0020df70 { int x[3]; ~stub_stub_B_0020df70() __asm__("stub_00207ed4"); };
__attribute__((noinline)) stub_stub_A_0020df70::~stub_stub_A_0020df70() { stub_any(); }
__attribute__((noinline)) stub_stub_B_0020df70::~stub_stub_B_0020df70() { stub_any(); }
struct D_0020df70 { int v[2]; stub_stub_A_0020df70 x; stub_stub_B_0020df70 y; Pe_0020df70 g; char q[8]; Pe_0020df70 a[16]; int n; ~D_0020df70(); };
D_0020df70::~D_0020df70() { stub_0020ba30(this); }
// as ._ZN10D_0020df70D1Ev 0020df70
