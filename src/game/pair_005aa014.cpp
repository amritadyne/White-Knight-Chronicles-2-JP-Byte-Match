#include "wkc2.h"
struct M { char z[12]; float a; char y[28]; float b; char x[24]; float c; }; struct S { char z[64]; float a, b; }; struct O { bool ok; float f; };
extern "C" { static float __attribute__((noinline)) stub_005a9c38(void* a0, float a1, float a2) { float r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; } }
extern "C" { static bool __attribute__((noinline)) stub_005a8c00(void* a0, float a1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" void fn_005aa014(S* s, O* o, M* m, S* q) { if (!q) q = s; float f = stub_005a9c38(s, m->a, m->b) * (m->c != 0.0f ? s->a : s->b); if (f < 0.0f) f = 0.0f; if (f > 1.0f) f = 1.0f; o->f = f; o->ok = !stub_005a8c00(q, 1.0f - f); }
