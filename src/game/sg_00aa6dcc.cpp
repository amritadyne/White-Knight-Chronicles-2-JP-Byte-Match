#include "wkc2.h"
extern "C" { void fn_00a92520(); void fn_00a91634(); }
struct F3_00aa6dcc { u16 a, b, c; };
void f_00aa6dcc(F3_00aa6dcc* t, int n) { if ((u32)(n - 6) <= 31) { fn_00a92520(); u16* p = (u16*)t; u16* q = p + 1; u16* r = p + 2; s64 v = ((u64)*r << 32 | *p) | (*q << 16 | (u64)1 << n); p[0] = v; p[1] = v >> 16; p[2] = v >> 32; fn_00a91634(); } }
// as ._Z10f_00aa6dccP11F3_00aa6dcci 00aa6dcc
