#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { G1() {} char z[8]; Y8* y; };
struct A { A() {} char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
extern int g_014a6300; struct S9 { char z[428]; u8 a, b; }; struct T { T() {} char z[8]; float t; float u; }; extern "C" { void fn_000c03cc(S9*, T*); void fn_0010312c(S*); }
extern "C" { static void __attribute__((noinline)) stub_0012bc28(S9* p0, float p1) { __asm__ volatile ("" : : "r"(p0), "f"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_0012ce18(S9* p0, float p1) { __asm__ volatile ("" : : "r"(p0), "f"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_0012f900(S9* p0, float p1) { __asm__ volatile ("" : : "r"(p0), "f"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_0012c790(S9* p0, float p1) { __asm__ volatile ("" : : "r"(p0), "f"(p1)); } }
extern "C" void fn_0012fce0(S9* s, T* t) { fn_000c03cc(s, t); stub_0012bc28(s, t->u); stub_0012ce18(s, t->t); __typeof__(t->t) x_0 = t->t; stub_0012f900(s, x_0); stub_0012c790(s, t->t); if (s->b) { int k = s->a ? 4501 : 4500; S* p = g_014a54b8->s; if (!g_014a6300) g_014a6300 = k; fn_0010312c(p); s->b = 0; s->a = 0;}}
