#include "wkc2.h"
extern "C" { u8 fn_0004fff4(void*, void*, void*); int fn_00bc3710(float); int fn_0004e6c8(void*, void*, void*, int, int); }
extern "C" { static float __attribute__((noinline)) stub_000450fc(void* p0, float p1, int p2, float p3) { float r; __asm__ volatile ("" : "=f"(r) : "r"(p0), "f"(p1), "r"(p2), "f"(p3)); return r; } }
extern "C" void fn_0004517c(void* w, void* v, void* id, u32* o, s16* x, s16* y, float f) { if (fn_0004fff4(w, v, id)) { *o = 0; return; } float t = stub_000450fc(o, 0.12f, 8, f); int a = fn_00bc3710((float)*x - t); int b = fn_00bc3710((float)*y - t); fn_0004e6c8(w, v, id, (s16)a, (s16)b); }
