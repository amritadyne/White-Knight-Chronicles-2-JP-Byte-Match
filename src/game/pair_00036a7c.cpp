#include "wkc2.h"
extern "C" { void fn_00bc3550(void*, int, u8); struct GG { u32 z, y; void* h; int a, b; } g_00036a7c_0; extern bool g_00036a7c_1; }
extern "C" {
extern "C" void fn_00036a7c(bool f) { if (g_00036a7c_0.h) { fn_00bc3550(g_00036a7c_0.h, g_00036a7c_0.a, f); fn_00bc3550(g_00036a7c_0.h, g_00036a7c_0.b, f); } g_00036a7c_1 = f; }
}
