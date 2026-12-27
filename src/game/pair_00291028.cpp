#include "wkc2.h"
#include "wkc2.h"
struct E { u32 f; float a, b; }; struct S { bool on; u32 n; E e[8]; };
extern "C" { static u8 __attribute__((noinline)) stub_00290e50(E* p0, int p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00290e78(E* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_00290eb4(E* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_00290ef0(E* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_00291028(S* s, float t, const float* l) { __typeof__(s->on) x_0 = s->on; if (x_0) for (long i = 0; i < s->n; i++) { E* e = &s->e[i]; if (stub_00290e50(e, 1)) { e->a += t; if (e->a > l[0]) stub_00290e78(e, 0); } if (stub_00290e50(e, 2)) { e->b += t; if (e->b > l[1]) { stub_00290eb4(e, 0); stub_00290ef0(e, 0); } } }}
