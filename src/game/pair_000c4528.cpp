#include "wkc2.h"
typedef vector float vf; struct V { union { vf v; float f[4]; }; }; extern "C" static bool __attribute__((noinline)) stub_000c43c8(void* p0, void* p1, void* p2, V* p3, int p4) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }

extern "C" {
extern "C" bool fn_000c4528(void* a, void* b, void* c, vf v) { V l; l.v = (vf){0, 0, 0, 0}; float* p = (float*)&v; l.f[0] = p[0]; l.f[1] = p[1]; l.f[2] = p[2]; l.f[3] = p[3]; return stub_000c43c8(a, b, c, &l, 4); }
}
