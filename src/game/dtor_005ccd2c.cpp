extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_005ccd2c { Bs_005ccd2c() __asm__("fn_000bf7c0"); virtual ~Bs_005ccd2c() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };
struct M_005ccd2c : Bs_005ccd2c { char p[260]; void* o; M_005ccd2c(void* q) { o = q; } virtual ~M_005ccd2c() { fin(); } };
extern "C" void stub_any();
struct stub_N_005ccd2c { stub_N_005ccd2c() __asm__("stub_005ca5ec"); ~stub_N_005ccd2c() __asm__("stub_005ca4cc"); int x[83]; };
__attribute__((noinline)) stub_N_005ccd2c::stub_N_005ccd2c() { __asm__(""); }
__attribute__((noinline)) stub_N_005ccd2c::~stub_N_005ccd2c() { stub_any(); }
extern "C" void fn_000368d4(void*, int);
struct Z2_005ccd2c { int a, b; Z2_005ccd2c() { a = 0; b = 0; } };
struct I_005ccd2c { char p[24]; Z2_005ccd2c a, b; char q[56]; };
struct Q_005ccd2c { int a, b, c, d; u8 e, f, g; int h; Q_005ccd2c() { a = -1; b = 0; c = 0; d = 0; e = 0; f = 0; g = 1; h = 0; fn_000368d4(this, 0); } };
struct D_005ccd2c { M_005ccd2c m; char z[32]; I_005ccd2c i[8]; char y[96]; stub_N_005ccd2c n; Q_005ccd2c q; D_005ccd2c(); };
D_005ccd2c::D_005ccd2c() : m(this) {}
// as ._ZN10D_005ccd2cC1Ev 005ccd2c
