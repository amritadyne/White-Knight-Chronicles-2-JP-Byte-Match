#include "wkc2.h"
struct G { char p[248]; u32 v; }; struct O { u32 z; u32 t; }; extern "C" { O* fn_00a13908(void*, u32); O* fn_00a13cc0(void*, u32); extern G* g_00a0f4d4_0; } extern "C" static void* __attribute__((noinline)) stub_00a0f27c(O* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00a0f4d4(void* s, u32 k) { O* o = fn_00a13908(s, k); if (!o) { o = fn_00a13cc0(s, k); if (!o) return; } o->t = g_00a0f4d4_0->v; { stub_00a0f27c(o); return; } }
}
