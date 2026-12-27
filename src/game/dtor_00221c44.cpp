#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P_00221c44 { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P_00221c44() { p = 0; } P_00221c44(const P_00221c44& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P_00221c44() { free(); } P_00221c44& operator=(const P_00221c44& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct Bs_00221c44 { Bs_00221c44() __asm__("fn_0003305c"); virtual ~Bs_00221c44() __asm__("fn_00032ff0"); char q[8]; };
struct RP_00221c44 { Ref<1> r; P_00221c44 p; };
struct D_00221c44 : Bs_00221c44 { void* a; void* b; RP_00221c44 x; int c, d, e, f, g; char w[44]; u16 h; D_00221c44(void*, void*, const RP_00221c44&); virtual ~D_00221c44(); };
D_00221c44::D_00221c44(void* i, void* j, const RP_00221c44& k) : a(i), b(j), x(k) { c = 0; d = 0; g = 0; h = 0; }
// as ._ZN10D_00221c44C1EPvS0_RK11RP_00221c44 00221c44
