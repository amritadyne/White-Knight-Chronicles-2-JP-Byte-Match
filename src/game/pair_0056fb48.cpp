#include "wkc2.h"
struct B { u32 a; void* t; }; struct O; extern "C" u32 fn_00571aa4(void*, u32); extern "C" static void __attribute__((noinline)) stub_0056f1a0(O* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0056f184(O* p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
struct O { u32 a, b, c; O() { stub_0056f1a0(this); } O(u32 x, u32 y) { stub_0056f184(this, x, y); } };
extern "C" {
extern "C" O fn_0056fb48(B* b, int k) { void* t = b->t; int n = 0; for (s64 i = 0; i < 16; i++) { u32 r = fn_00571aa4(t, i); if (r) { if (k == n) { O o(b->a, r); return o; } n++; } } return O(); }
}
