#include "wkc2.h"
#include "wkc2.h"
struct Y { char z[264]; void *a264, *a268, *a272; char z1[8]; void* a284; char z2[8]; void* a296; }; struct Q8 { char z[8]; Y* y; }; struct G { char z[76]; void* a76; char z1[28]; Q8* q; char z2[16]; void* a128; char z3[12]; void* a144; }; extern G* g_014a54b8;
extern "C" u8 fn_000fde80(void*, int, int, u32, const char*, int, int);
extern "C" int fn_00143bb0(const char* p, u32 n) { if (!p || !n) return 0; void* a = g_014a54b8->a128; for (u32 i = 0; i < n; i += 10) { u32 k = i + 10 > n ? (n - i) * 24 : 240; if (!fn_000fde80(a, 0, 4358, k, p + i * 24, 1, 0)) return 0; } return 1; }
