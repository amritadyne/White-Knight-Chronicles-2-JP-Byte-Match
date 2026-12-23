#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00bc37a0(void*);
extern "C" void fn_00bc3740(void*);
struct Res { void* p; Res() { p = 0; } Res(void* q) { p = q; if (p) fn_00bc37a0(p); } Res(const Res& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Res() { free(); } Res& operator=(const Res& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Bs_004d0e3c { virtual ~Bs_004d0e3c() __asm__("fn_000c3960"); char q[3088]; };
struct D_004d0e3c : Bs_004d0e3c { Res a, b; virtual ~D_004d0e3c(); };
D_004d0e3c::~D_004d0e3c() {}
// as ._ZN10D_004d0e3cD1Ev 004d0e3c
