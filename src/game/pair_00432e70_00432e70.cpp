#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
float fn_005a2b20(float);int __attribute__((noinline)) stub_00431684(void* a, int b) { return ((int*)a)[b]; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" int fn_00432e70(void* a, int b) { s16 x = stub_00431684(a, 0); s16 y = stub_00431684(a, 1); return (int)(x + fn_005a2b20((float)y) * b); }
