#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
struct S; struct Fa; struct Hh; struct Q8; struct P44; struct P68; struct Th;
struct A { char p0[124]; Fa* fa; S* s; Hh* h; char p1[4]; Q8* q; P44* m; char p2[20]; Th* th; };
extern A* g_014a54b8;
extern "C" { static void __attribute__((noinline)) stub_000fab88(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_00133390(P44*, void*);
extern "C" void fn_000ff348(S* s) { E* e = stub_000f9420(s, 40); if (e) { if (e->c && g_014a54b8->m) fn_00133390(g_014a54b8->m, (void*)e->c); e->clr(); stub_000fab88(s); } }
