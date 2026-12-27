#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
struct T { P p; T() {} T(const T& o) { p = o.p; } }; struct I { u32 off; u32* p; }; struct S { int z; P h; int z1; u32 it; P o; }; extern "C" { P fn_00bc47f0(u32, int); T fn_00bc4760(P); }
extern "C" { static void __attribute__((noinline)) stub_000c5208(S* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { static void __attribute__((noinline)) stub_000c5248(S* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" void fn_000c52a8(S* s, P g) { if (s->o) { I* i = (I*)(s->it + 4); stub_000c5208(s, g, fn_00bc47f0(*i->p + i->off, 0)); } else { T t = fn_00bc4760(s->h); stub_000c5248(s, g, t.p); } }
