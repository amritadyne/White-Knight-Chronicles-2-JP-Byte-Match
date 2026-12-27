#include "wkc2_ref.h"

struct X_0033701c { char p[12]; X_0033701c() __asm__("fn_00556538"); X_0033701c(const X_0033701c&); ~X_0033701c() __asm__("fn_00556554"); };
extern "C" { void* fn_0003f9e4(void*); int fn_0003f9e4i(void*) __asm__("fn_0003f9e4"); void* fn_0054bb50(); int fn_00189f14(void*); u8 fn_00563c90(void*, X_0033701c*, u16); int fn_00558c98(X_0033701c*); void fn_0003fab4(void*, int); }
struct L8_0033701c { int a, b; };
extern "C" int fn_0033701c(L8_0033701c* a) { L8_0033701c* b = a + 1; void* p = fn_0003f9e4(a); int n = fn_0003f9e4i(b); void* t = fn_0054bb50(); if (!t) return 0; u16 k = fn_00189f14(p); if (!k) return 0; X_0033701c x; bool r = fn_00563c90(t, &x, k) && n != fn_00558c98(&x); fn_0003fab4(b + 1, r); return 1; }
// as .fn_0033701c 0033701c
