#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void fn_000355d4(void*);
extern "C" void fn_00bc3740(void*);
extern "C" void __attribute__((noinline)) stub_0051affc(void* p0) { stub_any(); }
struct Ptr { void* p; ~Ptr() { if (p) { fn_00bc3740(p); p = 0; } } };
struct M { char p[204]; ~M() __asm__("fn_000cda8c"); };
struct Bs { virtual ~Bs() __asm__("fn_005195c8"); char q[60]; };
struct H { int h; ~H() { } };
struct D : Bs { M m; Ptr p; int h; virtual ~D(); };
extern "C" void fn_00035ad4(u32);
D::~D() { if (h != -1) { fn_00035ad4(h); h = -1; } else stub_0051affc(this); }
// as ._ZN1DD0Ev 00c2cfe4
// as ._ZN1DD1Ev 00c2d10c
