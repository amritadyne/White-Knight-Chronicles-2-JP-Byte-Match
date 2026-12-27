#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P_001c50b0 { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P_001c50b0() { p = 0; } P_001c50b0(const P_001c50b0& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P_001c50b0() { free(); } P_001c50b0& operator=(const P_001c50b0& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct Bs_001c50b0 { Bs_001c50b0() __asm__("fn_0003305c"); virtual ~Bs_001c50b0() __asm__("fn_00032ff0"); char q[8]; };
struct D_001c50b0 : Bs_001c50b0 { bool a; u8 b; P_001c50b0 c, d; D_001c50b0(u8, const P_001c50b0&, const P_001c50b0&); virtual ~D_001c50b0(); };
D_001c50b0::D_001c50b0(u8 k, const P_001c50b0& x, const P_001c50b0& y) : a(1), b(k), c(x), d(y) {}
// as ._ZN10D_001c50b0C1EhRK10P_001c50b0S2_ 001c50b0
