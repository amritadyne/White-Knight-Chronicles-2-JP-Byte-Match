#include "wkc2.h"
struct S { char p[1768]; u16 st; }; extern "C" static void __attribute__((noinline)) stub_00894084(S* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_00895220(S* p0, void* p1, int p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
extern "C" static void __attribute__((noinline)) stub_00896100(S* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" int fn_00897464(S* s, void* a) { switch (s->st) { case 2: stub_00896100(s, a, 0); s->st = 10; return 1; case 0: case 8: case 9: case 255: stub_00895220(s, a, 0, 0); s->st = 10; return 1; case 1: stub_00894084(s, a, 0); break; } s->st = 10; return 0; }
}
