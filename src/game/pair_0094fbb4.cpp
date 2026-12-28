#include "wkc2.h"
struct V3 { float x, y, z; }; extern "C" static void __attribute__((noinline)) stub_0094f944(void* p0, vector float p1) { __asm__ volatile ("" : : "r"(p0), "v"(p1)); }

extern "C" {
extern "C" void fn_0094fbb4(void* a, float x, float y, float z) { vector float t; V3* p = (V3*)&t; p->x = x; p->y = y; p->z = z; stub_0094f944(a, t); }
}
