#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
struct R { int z[2]; P a, b; }; struct S { u8 on; P h; int x[2]; P o; }; extern "C" { R* fn_00bc4770(P, int*, P); void fn_00bc4720(P, P); void fn_00bc4730(P, P); }
extern "C" { static u8 __attribute__((noinline)) stub_000c4da0(void* p0, R* p1, int p2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" void fn_000c5104(S* s, P g, P x) { u8 v = 0; if (!s->o) { R* r = fn_00bc4770(s->h, s->x, x); fn_00bc4720(g, r->a); fn_00bc4730(g, r->b); v = stub_000c4da0(g, r, s->on ^ 1); } if (!s->on) s->on = v; }
