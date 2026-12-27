extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void stub_any();
extern "C" void fn_000bf800(void*);
struct Bs_0068fa14 { Bs_0068fa14() __asm__("fn_000bf7c0"); virtual ~Bs_0068fa14() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };
struct M_0068fa14 : Bs_0068fa14 { char p[260]; void* o; M_0068fa14(void* q) { o = q; } virtual ~M_0068fa14() { fin(); } };
struct N_0068fa14 { N_0068fa14() __asm__("fn_00047d7c"); ~N_0068fa14() __asm__("fn_0004694c"); int x; };
extern "C" void* __attribute__((noinline)) stub_0068a704(void*) { __asm__(""); return 0; }
extern "C" void __attribute__((noinline)) stub_0068b408(void*, int) { stub_any(); }
struct D_0068fa14 { M_0068fa14 m; N_0068fa14 n; char z[4020]; int a4296, a4300, a4304; char y[12]; int a4320, a4324, a4328; int u; void* a4336; u8 b4340, b4341; char w[18]; int k; int a4364; D_0068fa14(); };
D_0068fa14::D_0068fa14() : m(this) { b4341 = 1; a4296 = 0; b4340 = 0; a4336 = stub_0068a704(this); stub_0068b408(this, 0); a4320 = -1; a4324 = -1; a4328 = -1; a4364 = 0; a4300 = 0; a4304 = 0; }
// as ._ZN10D_0068fa14C1Ev 0068fa14
