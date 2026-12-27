#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { static void __attribute__((noinline)) stub_00929054(void* p0, void* p1, int p2, void* p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } } union U { vf4 v; struct { int x, y, z, w; }; };
extern "C" void fn_0092931c(void* a, void* b, int x, int y, int z, int w) { U v; v.v = VF4(0.0f); v.x = x; v.y = y; v.z = z; v.w = w; stub_00929054(a, b, 4, &v, 1); }
