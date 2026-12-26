extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_SG");
struct U { u16 a, b; }; struct X;
struct At { Al* al; u32 b, c; u64 d, e;  };
struct Q { virtual void v0(); };
extern "C" { bool fn_00ac7650(); void fn_00adea8c(const char*, ...); bool fn_00c5eb48(X*); Q* fn_00ac8b04(X*); void fn_00ac96f4(X*); }
extern "C" { static __attribute__((noinline)) Q* fn_00ad0184(X* a0, const At* a1) { Q* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
Q* f(X* x, Al* al, U u, u32 b, u32 c, U v) { At a; a.al = al; a.b = b; a.c = c; a.d = 0; a.e = 0; return fn_00ad0184(x, &a); }
// as ._Z1fP1XP2Al1UjjS3_ 00ad03a4
