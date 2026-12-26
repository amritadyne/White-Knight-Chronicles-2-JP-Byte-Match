extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
static inline void slp(u64 n) { register u64 p1 __asm__("3") = n; register u64 k __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(p1), "+r"(k) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
struct Tm_00ae071c { u32 z[2]; double d; };
extern Tm_00ae071c tm __asm__("lbl_TM");
void f_00ae071c(s64 t) { s64 n = tb(); if (n >= t) return; s64 us = (u64)((double)(t - n) / tm.d); s64 ms = (us + 999) / 1000; if (ms == 0) ms = 1; slp(ms); }
// as ._Z10f_00ae071cx 00ae071c
