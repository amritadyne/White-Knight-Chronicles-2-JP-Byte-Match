#include "wkc2.h"
struct C2 { u32 a, b; }; struct F4 { float t[4]; void n() { t[0] /= 255.0f; t[1] /= 255.0f; t[2] /= 255.0f; t[3] /= 255.0f; } }; struct O { char p[48]; F4 a; }; extern "C" { float fn_0003fa18(C2*); int fn_0003f9e4(C2*); void fn_00524730(void*, F4*, F4*, F4*, int, int, int, float, float); } extern "C" static void* __attribute__((noinline)) stub_004e113c() { void* r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" static O* __attribute__((noinline)) stub_004e11c4() { O* r; __asm__ volatile ("" : "=r"(r) : ); return r; }

extern "C" {
extern "C" int fn_004f1edc(C2* s) { void* q = stub_004e113c(); O* o = stub_004e11c4(); F4 c; c.t[0] = fn_0003fa18(s++); F4* p = &o->a; c.t[1] = fn_0003fa18(s++); c.t[2] = fn_0003fa18(s++); c.t[3] = p->t[3]; float t = (float)fn_0003f9e4(s) * 0.0333333351f; c.n(); fn_00524730(q, p, p, &c, 0, 4, 0, t, t); return 1; }
}
