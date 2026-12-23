#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P_0022292c { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P_0022292c() { p = 0; } P_0022292c(const P_0022292c& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P_0022292c() { free(); } P_0022292c& operator=(const P_0022292c& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct Bs_0022292c { Bs_0022292c() __asm__("fn_0003305c"); virtual ~Bs_0022292c() __asm__("fn_00032ff0"); char q[8]; };
struct RP_0022292c { Ref<1> r; P_0022292c p; };
struct D_0022292c : Bs_0022292c { void* a; void* b; RP_0022292c x; int c, d, e, f, g; char w[44]; u16 h; D_0022292c(void*, void*, const RP_0022292c&); virtual ~D_0022292c(); };
D_0022292c::D_0022292c(void* i, void* j, const RP_0022292c& k) : a(i), b(j), x(k) { c = 0; d = 0; g = 0; h = 0; }
// as ._ZN10D_0022292cC1EPvS0_RK11RP_0022292c 0022292c
