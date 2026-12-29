#include "wkc2.h"
struct S { char p[1032]; char a[376]; char b[400]; float k1808; u32 z; float k1816; };
extern "C" static u8 __attribute__((noinline)) stub_000e1e6c(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u64 __attribute__((noinline)) stub_000e1e88(S* p0) { u64 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" { void fn_000e406c(void*, int); void fn_000ed058(void*, int); void fn_000e3f9c(void*, float); }
extern "C" void fn_000e2534(S* s, float dt) { if (stub_000e1e6c(s)) { if ((float)stub_000e1e88(s) == 0.0f) return; } else { float o = s->k1816; s->k1816 -= dt; if (o >= 0.0f && s->k1816 < 0.0f) fn_000e406c(s->b, 0); } if (s->k1808 > 0.0f) s->k1808 -= dt; else { fn_000ed058(s->a, 1); fn_000e3f9c(s->b, dt); } }
