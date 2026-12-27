#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[76]; int a[19]; int b[19]; };
extern "C" { static void __attribute__((noinline)) stub_001aaf04(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_001adf24(S* p0, int* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_001aafd0(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_001adf54(S* s, int k) { stub_001aaf04(s, 1 << (k + 11)); stub_001adf24(s, &s->a[k]); stub_001adf24(s, &s->b[k]); stub_001aafd0(s); }
