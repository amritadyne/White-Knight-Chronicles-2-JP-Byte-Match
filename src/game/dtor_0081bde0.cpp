extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_0081bde0 { Bs_0081bde0() __asm__("fn_000bf7c0"); virtual ~Bs_0081bde0() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };
struct M_0081bde0 : Bs_0081bde0 { char p[260]; void* o; M_0081bde0(void* q) { o = q; } virtual ~M_0081bde0() { fin(); } };
struct N_0081bde0 { N_0081bde0() __asm__("fn_00047d7c"); int x; };
struct GG_0081bde0 { char p[16]; void* p16; };
extern GG_0081bde0 g_G;
struct D_0081bde0 { int v; M_0081bde0 m; int v2; N_0081bde0 n; char q[4044]; int a[14]; char w[56]; bool f; char w2[212]; bool g; D_0081bde0(); };
D_0081bde0::D_0081bde0() : m(this) { g_G.p16 = this; a[7] = 0; a[8] = 0; a[9] = 0; a[10] = 0; a[11] = 0; a[12] = 0; a[13] = 0; a[6] = 0; a[0] = 0; f = 0; a[1] = 0; g = 0; a[4] = 0; a[5] = 0; }
// as ._ZN10D_0081bde0C1Ev 0081bde0
