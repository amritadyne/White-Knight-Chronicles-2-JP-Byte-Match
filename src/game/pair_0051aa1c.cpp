#include "wkc2.h"
struct V3_0051aa1c { float x, y, z; V3_0051aa1c() : x(0), y(0), z(0) {} };
struct Q_0051aa1c { u32 z[8]; }; extern "C" void fn_005249a4(void*);
struct Bs_0051aa1c { Bs_0051aa1c(int, int) __asm__("fn_0051a6d0"); ~Bs_0051aa1c() __asm__("fn_005195c8"); virtual void vk(); u32 z_[15]; };
struct D_0051aa1c : Bs_0051aa1c { float a, a1, a2; Q_0051aa1c q; V3_0051aa1c b, b1, b2; Q_0051aa1c r; V3_0051aa1c c, c1, c2; Q_0051aa1c s; V3_0051aa1c d, d1, d2; Q_0051aa1c t; int e, f; D_0051aa1c(); virtual void vk(); };
D_0051aa1c::D_0051aa1c() : Bs_0051aa1c(13, 1), a(0), a1(0), a2(0), e(-1), f(-1) { fn_005249a4(&q); fn_005249a4(&r); fn_005249a4(&s); fn_005249a4(&t); }
