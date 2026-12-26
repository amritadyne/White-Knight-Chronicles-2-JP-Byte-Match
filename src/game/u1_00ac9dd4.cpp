extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
s64 f_00ac9dd4(s64 t) { if (!likely(t > 0)) return 0; s64 n = tb(); s64 r = n + t; if (likely(n < r)) return r; return 0x7fffffffffffffffLL; }
// as ._Z10f_00ac9dd4x 00ac9dd4
