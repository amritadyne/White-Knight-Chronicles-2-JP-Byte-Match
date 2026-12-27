#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[15426]; s8 st; char zz; u16 k; char p1[2]; char d[136]; char n[128]; int id; char p2[660]; u8 c0; char z6; u16 c1; s8 c2; char p3[15]; u8 a0; char z9; u16 a1; char z8; s8 a2; char p4[6]; u16 b0; u8 b1; char z7; char t[256]; char p5[4520]; char q[16]; char p6[21864]; u8 on; char z5[7]; char nm[256]; u8 e0; char p7[15]; int id2; u8 e1; char p8[23]; s8 m; char z4[3]; int r; };
extern "C" { static void __attribute__((noinline)) stub_0011d378(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
struct V { int a[6]; }; extern "C" void fn_00bc54b0(V*, void*);
extern "C" int fn_00121b08(S* s) { if (s->m == 1) { V v = { { 0 } }; v.a[5] = 1; stub_0011d378(s); fn_00bc54b0(&v, s->q); s->a1 = 6; return 1; } if (s->m == 0) { s->a0 = 0; return 0; } return 1; }
