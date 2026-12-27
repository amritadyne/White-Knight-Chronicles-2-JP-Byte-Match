#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct Pr { int a, b; }; struct V4 { float x, y, z, w; }; float fn_0003fa18(void*); int fn_0003f9e4(void*); void fn_00524730(void*, void*, void*, V4*, int, int, int, float, float);u32 __attribute__((noinline)) stub_004e113c() { g_any++; return g_any; }
char* __attribute__((noinline)) stub_004e11c4() { g_any++; return (char*)g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct Gt { char p[16]; float f; }; extern Gt* g_014a54b8;
extern "C" int fn_004f14b4(Pr* p) { V4 v; v.x = fn_0003fa18(p++); v.y = fn_0003fa18(p++); v.z = fn_0003fa18(p++); v.w = fn_0003fa18(p++); int n = fn_0003f9e4(p); u32 q = stub_004e113c(); char* s = stub_004e11c4() + 6020;v.x /= 255.0f; v.y /= 255.0f; v.z /= 255.0f; v.w /= 255.0f; float f = n * g_014a54b8->f; fn_00524730((void*)q, s, s, &v, 0, 4, 0, f, f); return 1; }
