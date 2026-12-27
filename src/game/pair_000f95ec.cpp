#include "wkc2.h"
struct S { char p[578664]; int v; };extern "C" { static void* __attribute__((noinline)) stub_000f9420(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" int fn_000f95ec(S* s, int* o) { if (stub_000f9420(s, 43)) return 0; *o = s->v; return 1; }
