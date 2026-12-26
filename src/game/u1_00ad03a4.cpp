extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Al_00ad03a4 { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct SG_00ad03a4 { u32 z[2]; Al_00ad03a4* al; }; extern SG_00ad03a4 sg __asm__("lbl_SG");
struct U_00ad03a4 { u16 a, b; }; struct X_00ad03a4;
struct At_00ad03a4 { Al_00ad03a4* al; u32 b, c; u64 d, e;  };
struct Q_00ad03a4 { virtual void v0(); };
extern "C" { bool fn_00ac7650(); void fn_00adea8c(const char*, ...); bool fn_00c5eb48(X_00ad03a4*); Q_00ad03a4* fn_00ac8b04(X_00ad03a4*); void fn_00ac96f4(X_00ad03a4*); }
extern "C" { static __attribute__((noinline)) Q_00ad03a4* stub_fn_00ad0184(X_00ad03a4* a0, const At_00ad03a4* a1) { Q_00ad03a4* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
Q_00ad03a4* f_00ad03a4(X_00ad03a4* x, Al_00ad03a4* al, U_00ad03a4 u, u32 b, u32 c, U_00ad03a4 v) { At_00ad03a4 a; a.al = al; a.b = b; a.c = c; a.d = 0; a.e = 0; return stub_fn_00ad0184(x, &a); }
// as ._Z10f_00ad03a4P10X_00ad03a4P11Al_00ad03a410U_00ad03a4jjS3_ 00ad03a4
