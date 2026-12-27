#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void __attribute__((noinline)) stub_00128260(void* a) { g_any++; }
void __attribute__((noinline)) stub_00128208(void* a) { g_any++; }
void __attribute__((noinline)) stub_00127388(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { int k0; bool b4; char p[63]; bool b68; char p2[19]; char c88[36]; int k124, k128; char q132[960]; char q1092[1284]; char q2376[2568]; int k4944; char p5[4]; int k4952, k4956; char p6[8]; int k4968; bool b4972; int k4976, k4980, k4984, k4988; char p7[88]; u64 x : 32, y : 1, z : 31; int k5088; char p8[78]; bool b5170, b5171; int k5172; char p9[4]; char c5180[194]; char c5374[1982]; char c7356[128]; char s[16]; int k7500, k7504; };
extern "C" void fn_001283fc(A* a) { stub_00128260(a->q132); stub_00128208(a->q1092); stub_00127388(a->q2376); a->k0 = 0; a->b4 = 0; a->b68 = 0; fn_00bc2f30(a->c88, 0, 36); __builtin_memset(&a->k4952, 0, 8);
a->k4944 = 0;
a->k124 = 1;
a->y = 0;
a->x = 0;
a->k4968 = 0;
a->k128 = 0;
a->b5170 = 0;
a->b5171 = 0;
a->k5088 = 0;
a->k5172 = 0;
a->k4976 = 0;
a->k4980 = 0;
a->k4984 = 0;
a->k4988 = 0;
a->b4972 = 0;
fn_00bc2f30(a->c5180, 0, 194); fn_00bc2f30(a->c7356, 0, 128); __builtin_memset(a->s, 0, 16); fn_00bc2f30(a->c5374, 0, 1982); a->k7500 = 0; a->k7504 = 0; }
