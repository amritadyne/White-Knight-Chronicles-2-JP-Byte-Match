#include "wkc2.h"
struct V3_0051adb8 { float x, y, z; V3_0051adb8() : x(0), y(0), z(0) {} };
struct Q_0051adb8 { u32 z[8]; }; extern "C" void fn_005249a4(void*);
struct Bs_0051adb8 { Bs_0051adb8(int, int) __asm__("fn_0051a6d0"); ~Bs_0051adb8() __asm__("fn_005195c8"); virtual void vk(); u32 z_[15]; };
struct D_0051adb8 : Bs_0051adb8 { float a, a1, a2; Q_0051adb8 q; V3_0051adb8 b, b1, b2; Q_0051adb8 r; V3_0051adb8 c, c1, c2; Q_0051adb8 s; V3_0051adb8 d, d1, d2; Q_0051adb8 t; int e, f; D_0051adb8(); virtual void vk(); };
D_0051adb8::D_0051adb8() : Bs_0051adb8(13, 1), a(0), a1(0), a2(0), e(-1), f(-1) { fn_005249a4(&q); fn_005249a4(&r); fn_005249a4(&s); fn_005249a4(&t); }
