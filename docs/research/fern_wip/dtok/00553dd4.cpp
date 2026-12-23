extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" { X fn_00563dcc(void*, u16); u8 fn_00559300(void*); void fn_00558bf0(void*, int); }
extern "C" void* __attribute__((noinline)) stub_0054bb50() { stub_any(); return 0; }
struct Ms { int a; u16 b; u16 b2; u8 c; int d[2]; u32 e; char w[32]; };
struct Rs { u32 a, b; };
extern "C" Rs fn_00562b3c(void*, Ms*, int);
extern "C" void fn_00553dd4(u16 k) { void* t = stub_0054bb50(); if (t) { X x = fn_00563dcc(t, k); if (!fn_0055b318(&x) || !fn_00559300(&x)) return; fn_00558bf0(&x, 0); Ms m; m.b = 2; m.e = k; fn_00562b3c(t, &m, 1); } }
// as .fn_00553dd4 00553dd4
