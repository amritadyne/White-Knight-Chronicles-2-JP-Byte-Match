extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" { static __attribute__((noinline)) u64 fn_00ae1940(const u8* a0, int a1) { u64 r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
struct U { u8 x[4]; };
u64 f(void* t, U u, const u8* p) { return fn_00ae1940(p + 25, 5); }
// as ._Z1fPv1UPKh 00ae1a84
