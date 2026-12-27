#include "wkc2.h"
#include "wkc2.h"
struct D { int a, b, c; u8 d; int e; signed char f; void clr() { a = 0; b = 0; c = 0; d = 0; e = 0; f = 0; } D() { __builtin_memset(this, 0, 24); } }; extern "C" { int fn_00bc5730(int*, int, int, int, int, int, D*); void fn_000f3818(u32); void fn_000f382c(int); }
static inline void ad(int* o, D* d, int a, int b, int c, int e) { fn_00bc5730(o, a, b, c, e, 0, d); fn_000f3818(1); fn_000f382c(*o); }
extern "C" void fn_00140f48() { D d; int o; d.a = 200; d.b = 1; d.d = 16; d.f = 1; o = 0; ad(&o, &d, 0, 4, 5, 1); ad(&o, &d, 4, 4, 5, 1); ad(&o, &d, 8, 4, 5, 1); ad(&o, &d, 12, 4, 5, 1); ad(&o, &d, 16, 4, 5, 1); ad(&o, &d, 20, 4, 5, 1); ad(&o, &d, 24, 1, 1, 6); }
