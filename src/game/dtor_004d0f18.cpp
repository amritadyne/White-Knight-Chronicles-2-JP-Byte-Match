#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void fn_00bc3740(void*);
struct Ptr_004d0f18 { void* p; ~Ptr_004d0f18() { if (p) { fn_00bc3740(p); p = 0; } } };
struct stub_M1_004d0f18 { char p[3184]; ~stub_M1_004d0f18() __asm__("stub_004d0e3c"); };
__attribute__((noinline)) stub_M1_004d0f18::~stub_M1_004d0f18() { stub_any(); }
struct stub_M2_004d0f18 { char p[32]; ~stub_M2_004d0f18() __asm__("stub_004d0d60"); };
__attribute__((noinline)) stub_M2_004d0f18::~stub_M2_004d0f18() { stub_any(); }
struct Bs_004d0f18 { virtual ~Bs_004d0f18() __asm__("fn_000c3960"); char q[4]; };
struct D_004d0f18 : Bs_004d0f18 { Ptr_004d0f18 a, b; char z[16]; stub_M1_004d0f18 m; stub_M2_004d0f18 n; virtual ~D_004d0f18(); };
D_004d0f18::~D_004d0f18() {}
// as ._ZN10D_004d0f18D0Ev 004d0f18
