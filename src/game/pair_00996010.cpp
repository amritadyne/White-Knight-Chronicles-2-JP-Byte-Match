#include "wkc2.h"
#include "wkc2_vmath.h"
struct Vl { int t; int v; }; extern "C" { float fn_00bcd2b0(const Vl*); int fn_00bcd280(const Vl*); void fn_00a7965c(float, int); void fn_00bcd2c0(const Vl*); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" int fn_00996010(const Vl* a) { float v = fn_00bcd2b0(a++); int id = fn_00bcd280(a++); float f = 0.0f; switch (id) { case 0: f = v * 0.0174532924f; break; case 1: break; default: f = v * 0.0174532924f; } fn_00a7965c(f, 1); fn_00bcd2c0(a); return 1; }
