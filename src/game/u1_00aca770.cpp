extern "C" void stub_any();
#include "wkc2.h"
typedef __builtin_va_list va_list;
#define va_start(a, b) __builtin_va_start(a, b)
#define va_end(a) __builtin_va_end(a)
#define va_arg(a, b) __builtin_va_arg(a, b)
struct Op_00aca770;
extern "C" bool fn_00c5eb70(Op_00aca770*);
extern "C" { static __attribute__((noinline)) int stub_fn_00aca4e8(int a0, Op_00aca770* const* a1, s64 a2) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
int f_00aca770(s64 t, Op_00aca770* x, va_list ap) { int r = 0; bool w = false; while (x) { fn_00c5eb70(x); Op_00aca770* q = x; int e = stub_fn_00aca4e8(1, &q, t); if (e == 0x80010704) w = true; else if (e != 0) r = e; x = va_arg(ap, Op_00aca770*); } if (w) return 0x80010704; return r; }
// as ._Z10f_00aca770xP11Op_00aca770Pc 00aca770
