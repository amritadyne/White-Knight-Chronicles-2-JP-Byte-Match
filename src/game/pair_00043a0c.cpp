#include "wkc2.h"
struct T { u32 a[4]; }; extern struct { int z; union { T t; u32 a[4]; }; } g_00043a0c_1;
extern "C" u32 fn_00043a0c(float v) { u32 t[4] = {g_00043a0c_1.a[0], g_00043a0c_1.a[1], g_00043a0c_1.a[2], g_00043a0c_1.a[3]}; int i; if (v >= 1.0f) i = 0; else if (v >= 0.310000002f) i = 1; else if (v > 0.0f) i = 2; else i = 3; return t[i]; }
