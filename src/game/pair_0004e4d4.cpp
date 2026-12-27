#include "wkc2.h"
#include "wkc2.h"
struct E { int z; float x, y; };
extern "C" { static E* __attribute__((noinline)) stub_0004ccf0(void* p0, int p1, int p2) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00048ca4(void* p0, E* p1, s16* p2, s16* p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } }
extern "C" void fn_0004e4d4(void* m, int a, int b, s16 x, s16 y) { E* e = stub_0004ccf0(m, a, b); if (!e) return; s16 ox, oy; stub_00048ca4(m, e, &ox, &oy); e->x += x - ox; e->y += y - oy; }
