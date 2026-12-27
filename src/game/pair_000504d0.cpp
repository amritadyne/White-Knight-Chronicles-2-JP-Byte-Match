#include "wkc2.h"
extern "C" { static void* __attribute__((noinline)) stub_0004ccf0(void* a0, void* a1, void* a2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00049fb0(void* a0, s16 a1, s16 a2, s16 a3, s16 a4, float a5, void* a6) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5), "r"(a6)); } }
extern "C" { static void __attribute__((noinline)) stub_0004a014(void* a0, int a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
extern "C" void fn_000504d0(void* a, void* b, void* c, int d, int e, int f, int g, float h, s8 k, u32 i) { void* t = stub_0004ccf0(a, b, c); if (t) { stub_00049fb0(t, d, e, f, g, h, (void*)i); stub_0004a014(t, k); } }
