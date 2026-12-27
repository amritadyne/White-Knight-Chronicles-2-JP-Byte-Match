extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_00553dd4 { char p[12]; X_00553dd4() __asm__("fn_00556538"); X_00553dd4(const X_00553dd4&); ~X_00553dd4() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" { X_00553dd4 fn_00563dcc(void*, u16); u8 fn_00559300(void*); void fn_00558bf0(void*, int); }
extern "C" void* __attribute__((noinline)) stub_0054bb50() { stub_any(); return 0; }
struct Ms_00553dd4 { int a; u16 b; u16 b2; u8 c; int d[2]; u32 e; char w[32]; };
struct Rs_00553dd4 { u32 a, b; };
extern "C" Rs_00553dd4 fn_00562b3c(void*, Ms_00553dd4*, int);
extern "C" void fn_00553dd4(u16 k) { void* t = stub_0054bb50(); if (t) { X_00553dd4 x = fn_00563dcc(t, k); if (!fn_0055b318(&x) || !fn_00559300(&x)) return; fn_00558bf0(&x, 0); Ms_00553dd4 m; m.b = 2; m.e = k; fn_00562b3c(t, &m, 1); } }
// as .fn_00553dd4 00553dd4
