#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[264]; void* l; };
extern "C" { s8 fn_003d5594(void*, int); void fn_003d55c8(void*, int, int); }
extern "C" int __attribute__((noinline)) stub_0041ee50() { int r; asm volatile("" : "=r"(r)); return r; }
extern "C" void fn_0041f8b8() { int n = stub_0041ee50(); if (g_014a54b8->g && g_014a54b8->g->y && g_014a54b8->g->y->l) { void* l; l = g_014a54b8->g->y->l; for (u32 i = 0; i < n + 1; i++) if (0 <= fn_003d5594(l, i)) fn_003d55c8(l, i, 0);} }
