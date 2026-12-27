extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct E_00ada57c { u32 a[76]; }; struct PL_00ada57c { u64 b[4]; E_00ada57c e[256]; }; PL_00ada57c pl __asm__("lbl_PL");
void f_00ada57c(E_00ada57c* p) { s32 i = p - pl.e; int k = i / 64; int j = i % 64; u64 m; if (likely((u32)i <= 255)) { m = (u64)1 << (63 - j); if (likely((pl.b[k] & m) != 0)) pl.b[k] &= ~m; } }
// as ._Z10f_00ada57cP10E_00ada57c 00ada57c
