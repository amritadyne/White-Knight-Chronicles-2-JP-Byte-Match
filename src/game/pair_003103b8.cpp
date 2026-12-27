#include "wkc2.h"
extern "C" { static void* __attribute__((noinline)) stub_0030fe54(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } struct E { int a[3]; }; struct S { char p[268]; int on; char q[132]; E e[12]; };
extern "C" void* fn_003103b8(S* s, void* x) { if (!s->on) return 0; int i = 1; do { void* r = stub_0030fe54(x, &s->e[i]); if (r) return r; } while (++i <= 10); return 0; }
