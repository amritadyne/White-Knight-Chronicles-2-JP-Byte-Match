extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct T { u32 z[90]; u32 w360; }; struct Op { u32 z[12]; u32 fl; u32 z2[3]; int ty; u32 z3[22]; T* t; }; struct U { u16 a, b; };
extern "C" { static __attribute__((noinline)) void fn_00acf3b0(T* a0, Op* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
void f(void* k, Op* o) { if (k || o->ty != 13) fn_00acf3b0(o->t, o); }
// as ._Z1fPvP2Op 00acf438
