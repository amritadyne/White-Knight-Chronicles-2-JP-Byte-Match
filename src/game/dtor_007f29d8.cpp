extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_007f29d8 { Bs_007f29d8() __asm__("fn_000bf7c0"); virtual ~Bs_007f29d8() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };
struct M_007f29d8 : Bs_007f29d8 { char p[260]; void* o; M_007f29d8(void* q) { o = q; } virtual ~M_007f29d8() { fin(); } };
struct N_007f29d8 { N_007f29d8() __asm__("fn_00047d7c"); ~N_007f29d8() __asm__("fn_0004694c"); int x; };
extern "C" void __attribute__((noinline)) stub_007e4fc4() { __asm__(""); }
extern "C" void __attribute__((noinline)) stub_007e5024() { __asm__(""); }
struct B2_007f29d8 { B2_007f29d8() __asm__("fn_0008a2f8"); int x; };
struct D_007f29d8 { M_007f29d8 m; N_007f29d8 n; char w276[4044]; int v4320; char w4324[4]; int v4328; int v4332; int v4336; u8 v4340; char w4341[247]; int v4588; int v4592; u16 v4596; char w4598[3]; u8 v4601; u8 v4602; char w4603[57]; int v4660; int v4664; int v4668; char w4672[432]; int v5104; char w5108[50]; u8 v5158; u8 v5159; int v5160; B2_007f29d8 b; D_007f29d8(); };
D_007f29d8::D_007f29d8() : m(this) { v4320 = 0; v4328 = 0; v4332 = 0; v4340 = 0; v4601 = 0; v4602 = 0; v4596 = 0; v4336 = -1; v4588 = -1; v4592 = -1; v4660 = 0; v5158 = 0; v5104 = -1; v4664 = 0; v5159 = 0; v4668 = 0; v5160 = 0; stub_007e4fc4(); stub_007e5024(); }
// as ._ZN10D_007f29d8C1Ev 007f29d8
