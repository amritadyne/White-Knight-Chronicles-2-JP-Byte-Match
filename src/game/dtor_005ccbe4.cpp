extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_005ccbe4 { Bs_005ccbe4() __asm__("fn_000bf7c0"); virtual ~Bs_005ccbe4() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };
struct M_005ccbe4 : Bs_005ccbe4 { char p[260]; void* o; M_005ccbe4(void* q) { o = q; } virtual ~M_005ccbe4() { fin(); } };
extern "C" void stub_any();
struct stub_N_005ccbe4 { stub_N_005ccbe4() __asm__("stub_005ca5ec"); ~stub_N_005ccbe4() __asm__("stub_005ca4cc"); int x[83]; };
__attribute__((noinline)) stub_N_005ccbe4::stub_N_005ccbe4() { __asm__(""); }
__attribute__((noinline)) stub_N_005ccbe4::~stub_N_005ccbe4() { stub_any(); }
extern "C" void fn_000368d4(void*, int);
struct Z2_005ccbe4 { int a, b; Z2_005ccbe4() { a = 0; b = 0; } };
struct I_005ccbe4 { char p[24]; Z2_005ccbe4 a, b; char q[56]; };
struct Q_005ccbe4 { int a, b, c, d; u8 e, f, g; int h; Q_005ccbe4() { a = -1; b = 0; c = 0; d = 0; e = 0; f = 0; g = 1; h = 0; fn_000368d4(this, 0); } };
struct D_005ccbe4 { M_005ccbe4 m; char z[32]; I_005ccbe4 i[8]; char y[96]; stub_N_005ccbe4 n; Q_005ccbe4 q; D_005ccbe4(); };
D_005ccbe4::D_005ccbe4() : m(this) {}
// as ._ZN10D_005ccbe4C1Ev 005ccbe4
