extern "C" void stub_any();
#include "wkc2.h"
typedef __builtin_va_list va_list;
#define va_start(a, b) __builtin_va_start(a, b)
#define va_end(a) __builtin_va_end(a)
extern "C" { static __attribute__((noinline)) s64 fn_00ac9dd4(s64 a0) { s64 r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int fn_00aca770(s64 a0, void* a1, va_list a2) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
int f(s64 t, void* q, ...) { va_list ap; va_start(ap, q); return fn_00aca770(fn_00ac9dd4(t), q, ap); }
// as ._Z1fxPvz 00aca8e4
