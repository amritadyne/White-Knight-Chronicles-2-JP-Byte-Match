#include "wkc2.h"
extern "C" struct G { G() {} char z[128]; void* p; }; extern G* g_014a54b8; extern "C" u8 fn_000fde80(void*, int, int, int, void*, int, int); extern "C" u8 fn_00143e58(u32 a, u64 b, u32 c) { u32 m[3] = {0}; __typeof__(g_014a54b8->p) x_1 = g_014a54b8->p; m[0] = a; m[1] = b; m[2] = c; u32 x_0 = fn_000fde80(x_1, 0, 4116, 12, &m, 1, 0); return x_0;}
