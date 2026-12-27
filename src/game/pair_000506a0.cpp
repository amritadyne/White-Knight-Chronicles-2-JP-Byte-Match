#include "wkc2.h"
struct R { int a; float x, y; }; extern "C" {
static R* __attribute__((noinline)) stub_0004ccf0(void* a, int b, int c) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b), "r"(c)); return r; }
static void __attribute__((noinline)) stub_00049fb0(void* p, short a, short b, short c, short d, float f, void* q) { __asm__ volatile ("" : : "r"(p), "r"(a), "r"(b), "r"(c), "r"(d), "f"(f), "r"(q)); }
static void __attribute__((noinline)) stub_0004a014(void* p, int k) { __asm__ volatile ("" : : "r"(p), "r"(k)); }
extern "C" void fn_000506a0(void* a, int b, int c, int d, int e, float f, void* q) { R* r = stub_0004ccf0(a, b, c); if (r) { stub_00049fb0(r, (short)r->x, (short)r->y, d, e, f, q); stub_0004a014(r, 0); } } }
