extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Al_00ad0184 { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct SG_00ad0184 { u32 z[2]; Al_00ad0184* al; }; extern SG_00ad0184 sg __asm__("lbl_SG");
struct U_00ad0184 { u16 a, b; }; struct X_00ad0184;
struct At_00ad0184 { Al_00ad0184* al; u32 b, c; u64 d, e;  };
struct Q_00ad0184 { virtual void v0(); };
extern "C" { bool fn_00ac7650(); void fn_00adea8c(const char*, ...); bool fn_00c5eb48(X_00ad0184*); Q_00ad0184* fn_00ac8b04(X_00ad0184*); void fn_00ac96f4(X_00ad0184*); }
struct T_00ad0184 : Q_00ad0184 { u32 z[147]; };
extern "C" { static __attribute__((noinline)) void stub_fn_00acf90c(void* a0, X_00ad0184* a1, const At_00ad0184* a2) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2) : "memory"); stub_any(); } }
static inline Q_00ad0184* mk(void* m, X_00ad0184* x, const At_00ad0184* a) { stub_fn_00acf90c(m, x, a); return (Q_00ad0184*)m; }
Q_00ad0184* f_00ad0184(X_00ad0184* x, const At_00ad0184* at) { Q_00ad0184* r = 0; if (!fn_00ac7650()) { fn_00adea8c("Must call FIOSInit before fios::scheduler::createSchedulerForMedia!\n"); } else if (likely(fn_00c5eb48(x))) { r = fn_00ac8b04(x); if (r == 0) { fn_00ac96f4(x); At_00ad0184 a; a.al = 0; a.b = 128; a.c = 64; a.d = 0; a.e = 0; if (at) a = *at; Al_00ad0184* al = a.al; if (al == 0) al = sg.al; r = 0; void* m = al->v0(592, 0x10100103, 0, 0); if (m) { r = (Q_00ad0184*)m; stub_fn_00acf90c(m, x, &a); } if (r != fn_00ac8b04(x)) { if (r) { r->v0(); al->v1(r, 0x10100103, 0, 0); } fn_00ac8b04(x); r = 0; }  } else r = 0; } return r; }
// as ._Z10f_00ad0184P10X_00ad0184PK11At_00ad0184 00ad0184
