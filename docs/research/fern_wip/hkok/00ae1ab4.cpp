extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" { static __attribute__((noinline)) s64 fn_00ae1970(const void* a0) { s64 r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
struct T { u32 z[4]; int w16; }; struct U { u16 a, b; };
static inline bool iz(T* t) { return t->w16 == 0; }
int f(T* t, U u, const void* p) { int a = t->w16 == 0; s64 r = fn_00ae1970(p); if (__builtin_expect(a, 0)) return 1; return r == -1; }
// as ._Z1fP1T1UPKv 00ae1ab4
