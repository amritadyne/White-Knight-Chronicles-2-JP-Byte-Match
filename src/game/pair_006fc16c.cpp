#include "wkc2.h"
struct E { E() {} char p[404]; void* r; }; struct S; extern "C" void fn_0004dfc8(void*, void*, u32, int, int); extern "C" { static void __attribute__((noinline)) stub_006fad28(S* p0, E* p1, s16 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } } struct S { char p[204]; u32 h; char z[294]; bool a; char q[5]; u8 b; int dr(E* e, void* r) { if (a && b) { stub_006fad28(this, e, -1); fn_0004dfc8(e, r, h, 1, 0); } return 1; } }; 
extern "C" int fn_006fc16c(S* s, int a, int b, E* e) { void* r = e->r; if (s->a && s->b) { stub_006fad28(s, e, -1); fn_0004dfc8(e, r, s->h, 1, 0); } return 1; }

