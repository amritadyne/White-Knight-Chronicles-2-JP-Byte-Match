#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P() { p = 0; } P(const P& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P() { free(); } P& operator=(const P& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct Bs { Bs() __asm__("fn_0003305c"); virtual ~Bs() __asm__("fn_00032ff0"); char q[8]; };
struct RP { Ref<1> r; P p; };
struct D : Bs { void* a; void* b; RP x; int c, d, e, f, g; char w[44]; u16 h; D(void*, void*, const RP&); virtual ~D(); };
D::D(void* i, void* j, const RP& k) : a(i), b(j), x(k) { c = 0; d = 0; g = 0; h = 0; }
// as ._ZN1DC1EPvS0_RK2RP 0022292c
