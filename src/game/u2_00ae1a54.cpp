extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" { static __attribute__((noinline)) u64 stub_fn_00ae1940(const u8* a0, int a1) { u64 r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
struct U_00ae1a54 { u8 x[4]; };
u64 f_00ae1a54(void* t, U_00ae1a54 u, const u8* p) { return stub_fn_00ae1940(p + 20, 5); }
// as ._Z10f_00ae1a54Pv10U_00ae1a54PKh 00ae1a54
