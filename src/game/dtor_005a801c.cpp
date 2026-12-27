extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_005a801c { char p[12]; X_005a801c() __asm__("fn_00556538"); X_005a801c(const X_005a801c&); ~X_005a801c() __asm__("fn_00556554"); };
extern "C" X_005a801c fn_00563dcc(void*, u16);
extern int G;
extern "C" void* __attribute__((noinline)) stub_005a5b9c() { stub_any(); return 0; }
extern "C" float __attribute__((noinline)) stub_005a7f18(X_005a801c*, X_005a801c*) { stub_any(); return 0; }
extern "C" float fn_005a801c(u16 a, u16 b) { void* p = stub_005a5b9c(); X_005a801c x = fn_00563dcc(p, a); X_005a801c y = fn_00563dcc(p, b); return stub_005a7f18(&x, &y); }
// as .fn_005a801c 005a801c
