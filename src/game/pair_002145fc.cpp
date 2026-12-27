#include "wkc2.h"
struct R { char p[12]; u32 z : 10; bool f : 1; u32 y : 21; char q[44]; u8 b; }; struct E { u32 k; char q[328]; u16 w; char p[50]; }; struct S { char p[280]; s16 n; char q[118]; E e[1]; }; struct G { void* a; };
extern G* g_014fae3c; extern "C" R* fn_002e59c8(void*, u32); extern "C" { static void __attribute__((noinline)) stub_002144b8(S* p0, u16 p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } } 
extern "C" void fn_002145fc(S* s) { void* g = g_014fae3c->a; for (int i = 0; i < s->n; i++) { if (!(s->e[i].w & 8)) { R* r = fn_002e59c8(g, s->e[i].k); if (r && r->b && r->f) { if (!(s->e[i].w & 16)) if (!(s->e[i].w & 512)) stub_002144b8(s, i, 0); } } } }
