extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" { static __attribute__((noinline)) s64 stub_fn_00ae1970(const void* a0) { s64 r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
struct T_00ae1ab4 { u32 z[4]; int w16; }; struct U_00ae1ab4 { u16 a, b; };
static inline bool iz(T_00ae1ab4* t) { return t->w16 == 0; }
int f_00ae1ab4(T_00ae1ab4* t, U_00ae1ab4 u, const void* p) { int a = t->w16 == 0; s64 r = stub_fn_00ae1970(p); if (__builtin_expect(a, 0)) return 1; return r == -1; }
// as ._Z10f_00ae1ab4P10T_00ae1ab410U_00ae1ab4PKv 00ae1ab4
