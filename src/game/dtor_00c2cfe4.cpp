#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void fn_000355d4(void*);
extern "C" void fn_00bc3740(void*);
extern "C" void __attribute__((noinline)) stub_0051affc(void* p0) { stub_any(); }
struct Ptr_00c2cfe4 { void* p; ~Ptr_00c2cfe4() { if (p) { fn_00bc3740(p); p = 0; } } };
struct M_00c2cfe4 { char p[204]; ~M_00c2cfe4() __asm__("fn_000cda8c"); };
struct Bs_00c2cfe4 { virtual ~Bs_00c2cfe4() __asm__("fn_005195c8"); char q[60]; };
struct H_00c2cfe4 { int h; ~H_00c2cfe4() { } };
struct D_00c2cfe4 : Bs_00c2cfe4 { M_00c2cfe4 m; Ptr_00c2cfe4 p; int h; virtual ~D_00c2cfe4(); };
extern "C" void fn_00035ad4(u32);
D_00c2cfe4::~D_00c2cfe4() { if (h != -1) { fn_00035ad4(h); h = -1; } else stub_0051affc(this); }
// as ._ZN10D_00c2cfe4D0Ev 00c2cfe4
// as ._ZN10D_00c2cfe4D1Ev 00c2d10c
