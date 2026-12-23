#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" { void* fn_0003f9e4(void*); int fn_0003f9e4i(void*) __asm__("fn_0003f9e4"); void* fn_0054bb50(); int fn_00189f14(void*); u8 fn_00563c90(void*, X*, u16); int fn_00558c98(X*); void fn_0003fab4(void*, int); }
struct L8 { int a, b; };
extern "C" int fn_0033701c(L8* a) { L8* b = a + 1; void* p = fn_0003f9e4(a); int n = fn_0003f9e4i(b); void* t = fn_0054bb50(); if (!t) return 0; u16 k = fn_00189f14(p); if (!k) return 0; X x; bool r = fn_00563c90(t, &x, k) && n != fn_00558c98(&x); fn_0003fab4(b + 1, r); return 1; }
// as .fn_0033701c 0033701c
