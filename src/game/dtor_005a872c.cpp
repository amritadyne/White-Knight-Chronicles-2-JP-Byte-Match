extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_005a872c { char p[12]; X_005a872c() __asm__("fn_00556538"); X_005a872c(const X_005a872c&); ~X_005a872c() __asm__("fn_00556554"); };
extern "C" X_005a872c fn_00563dcc(void*, u16);
extern int G;
extern "C" void* __attribute__((noinline)) stub_005a5b9c() { stub_any(); return 0; }
extern "C" float __attribute__((noinline)) stub_005a85a8(X_005a872c*, X_005a872c*, u8) { stub_any(); return 0; }
extern "C" float fn_005a872c(u16 a, u16 b, u8 c) { void* p = stub_005a5b9c(); X_005a872c x = fn_00563dcc(p, a); X_005a872c y = fn_00563dcc(p, b); return stub_005a85a8(&x, &y, c); }
// as .fn_005a872c 005a872c
