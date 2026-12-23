extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_005a824c { char p[12]; X_005a824c() __asm__("fn_00556538"); X_005a824c(const X_005a824c&); ~X_005a824c() __asm__("fn_00556554"); };
extern "C" X_005a824c fn_00563dcc(void*, u16);
extern int G;
extern "C" void* __attribute__((noinline)) stub_005a5b9c() { stub_any(); return 0; }
extern "C" float __attribute__((noinline)) stub_005a8114(X_005a824c*, X_005a824c*) { stub_any(); return 0; }
extern "C" float fn_005a824c(u16 a, u16 b) { void* p = stub_005a5b9c(); X_005a824c x = fn_00563dcc(p, a); X_005a824c y = fn_00563dcc(p, b); return stub_005a8114(&x, &y); }
// as .fn_005a824c 005a824c
