extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct T_00acf438 { u32 z[90]; u32 w360; }; struct Op_00acf438 { u32 z[12]; u32 fl; u32 z2[3]; int ty; u32 z3[22]; T_00acf438* t; }; struct U_00acf438 { u16 a, b; };
extern "C" { static __attribute__((noinline)) void stub_fn_00acf3b0(T_00acf438* a0, Op_00acf438* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
void f_00acf438(void* k, Op_00acf438* o) { if (k || o->ty != 13) stub_fn_00acf3b0(o->t, o); }
// as ._Z10f_00acf438PvP11Op_00acf438 00acf438
