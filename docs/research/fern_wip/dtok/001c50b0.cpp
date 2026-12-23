#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P() { p = 0; } P(const P& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P() { free(); } P& operator=(const P& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct Bs { Bs() __asm__("fn_0003305c"); virtual ~Bs() __asm__("fn_00032ff0"); char q[8]; };
struct D : Bs { bool a; u8 b; P c, d; D(u8, const P&, const P&); virtual ~D(); };
D::D(u8 k, const P& x, const P& y) : a(1), b(k), c(x), d(y) {}
// as ._ZN1DC1EhRK1PS2_ 001c50b0
