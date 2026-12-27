#include "wkc2.h"
struct E { E() {} char p[404]; void* r; }; struct S; extern "C" void fn_0004dfc8(void*, void*, u32, int, int); extern "C" { static void __attribute__((noinline)) stub_00767098(S* p0, E* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct S { char p[124]; u32 h; int z; bool a; char q[928]; u8 b; int dr(E* e, void* r) { if (a && b) { stub_00767098(this, e); fn_0004dfc8(e, r, h, 1, 0); } return 1; } }; 
extern "C" int fn_00767938(S* s, int a, int b, E* e) { void* r = e->r; if (s->a && s->b) { stub_00767098(s, e); fn_0004dfc8(e, r, s->h, 1, 0); } return 1; }
