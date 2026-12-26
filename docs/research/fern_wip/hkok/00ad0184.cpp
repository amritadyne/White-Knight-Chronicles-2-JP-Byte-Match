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
struct T : Q { u32 z[147]; };
extern "C" { static __attribute__((noinline)) void fn_00acf90c(void* a0, X* a1, const At* a2) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2) : "memory"); stub_any(); } }
static inline Q* mk(void* m, X* x, const At* a) { fn_00acf90c(m, x, a); return (Q*)m; }
Q* f(X* x, const At* at) { Q* r = 0; if (!fn_00ac7650()) { fn_00adea8c("x"); } else if (likely(fn_00c5eb48(x))) { r = fn_00ac8b04(x); if (r == 0) { fn_00ac96f4(x); At a; a.al = 0; a.b = 128; a.c = 64; a.d = 0; a.e = 0; if (at) a = *at; Al* al = a.al; if (al == 0) al = sg.al; r = 0; void* m = al->v0(592, 0x10100103, 0, 0); if (m) { r = (Q*)m; fn_00acf90c(m, x, &a); } if (r != fn_00ac8b04(x)) { if (r) { r->v0(); al->v1(r, 0x10100103, 0, 0); } fn_00ac8b04(x); r = 0; }  } else r = 0; } return r; }
// as ._Z1fP1XPK2At 00ad0184
