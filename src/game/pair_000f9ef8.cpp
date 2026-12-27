#include "wkc2.h"
struct S { char p[774392]; int v; };extern "C" { static void* __attribute__((noinline)) stub_000f9420(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" { static void __attribute__((noinline)) stub_000f9e34(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" { static int __attribute__((noinline)) stub_000f9eec(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" int fn_000f9ef8(S* s) { if (stub_000f9420(s, 23)) stub_000f9e34(s); else s->v = -1; return stub_000f9eec(s, 7); }
