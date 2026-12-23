extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" X fn_00563dcc(void*, u16);
extern int G;
extern "C" void* __attribute__((noinline)) stub_005a5b9c() { stub_any(); return 0; }
extern "C" float __attribute__((noinline)) stub_005a79fc(X*, X*) { stub_any(); return 0; }
extern "C" float fn_005a7bd0(u16 a, u16 b) { void* p = stub_005a5b9c(); X x = fn_00563dcc(p, a); X y = fn_00563dcc(p, b); return stub_005a79fc(&x, &y); }
// as .fn_005a7bd0 005a7bd0
