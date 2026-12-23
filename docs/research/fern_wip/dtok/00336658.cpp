#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" { void* fn_0054bb50(); int fn_005648d0(void*); u8 fn_0056b89c(void*, X*, u32); u8 fn_005594e0(void*); void fn_0003fab4(void*, int); }
static inline bool any() { void* t = fn_0054bb50(); if (t) { int n = fn_005648d0(t); for (int i = 0; i != n; i++) { X x; if (fn_0056b89c(t, &x, i) && fn_005594e0(&x)) return true; } } return false; }
extern "C" int fn_00336658(void* L) { fn_0003fab4(L, any()); return 1; }
// as .fn_00336658 00336658
