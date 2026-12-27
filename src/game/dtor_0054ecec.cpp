extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0054ecec { char p[12]; X_0054ecec() __asm__("fn_00556538"); X_0054ecec(const X_0054ecec&); ~X_0054ecec() __asm__("fn_00556554"); };
extern "C" { int fn_005648d0(void*); u8 fn_0056b89c(void*, X_0054ecec*, u32); u8 fn_005594e0(void*); void fn_005575f4(void*, u8); }
extern "C" void* __attribute__((noinline)) stub_0054bb50() { stub_any(); return 0; }
extern "C" void fn_0054ecec(u8 k) { void* t = stub_0054bb50(); if (t) { int n = fn_005648d0(t); for (int i = 0; i != n; i++) { X_0054ecec x; if (fn_0056b89c(t, &x, i) && !fn_005594e0(&x)) fn_005575f4(&x, k); } } }
// as .fn_0054ecec 0054ecec
