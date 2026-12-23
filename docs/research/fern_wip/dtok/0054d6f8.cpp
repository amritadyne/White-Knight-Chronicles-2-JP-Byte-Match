extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" { int fn_005648d0(void*); u8 fn_0056b89c(void*, X*, u32); s8 fn_00559430(void*); void fn_005a7170(void*); }
extern "C" void* __attribute__((noinline)) stub_0054bb50() { stub_any(); return 0; }
extern "C" void fn_0054d6f8() { void* t = stub_0054bb50(); int n = fn_005648d0(t); for (int i = 0; i != n; i++) { X x; if (fn_0056b89c(t, &x, i) && fn_00559430(&x) == 0) fn_005a7170(&x); } }
// as .fn_0054d6f8 0054d6f8
