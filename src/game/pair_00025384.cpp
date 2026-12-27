#include "wkc2.h"
#include "wkc2.h"
struct S; struct O; struct P { u8 a0, a1, a2, a3, a4, a5; char z[2]; int i8; int i12; };
extern "C" { static O* __attribute__((noinline)) stub_000194e4(S* p0, int p1) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static P* __attribute__((noinline)) stub_00019bd0(O* p0, int p1) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_0002510c(S* p0, P* p1, u8 p2, u8 p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } }
extern "C" void fn_00025384(S* s, int a, int b, int all, int c) { O* o = stub_000194e4(s, a); if (!o) return; P* p = stub_00019bd0(o, b); if (!p) return; if (!p->a0) return; if (all) p->i12 = 0; else { p->i12--; if (p->i12 > 0) return; } stub_0002510c(s, p, all, c); }
