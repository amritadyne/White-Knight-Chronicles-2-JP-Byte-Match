#include "wkc2.h"
#include "wkc2.h"
struct T { int a[8]; }; struct S { char z[1824]; T t; }; extern void* g_014e17a8;
extern "C" { static T* __attribute__((noinline)) stub_002a9cd0(void* p0, void* p1) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void fn_002a9d28(S* s, void* k, T* p) { if (!p) { if (!g_014e17a8) return; p = stub_002a9cd0(g_014e17a8, k); if (!p) return; } s->t = *p; }
