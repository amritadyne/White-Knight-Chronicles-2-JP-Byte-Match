#include "wkc2.h"
#include "wkc2.h"
struct Q { int k; int z; int a[16]; int n; }; extern "C" { void fn_000e9958(Q*, int); void fn_000e98e4(Q*); }
struct S { char z[16]; char x[152]; Q q; char z1[0]; }; struct S2 { char z[244]; bool on; };
extern "C" { static void __attribute__((noinline)) stub_000ec598(Q* p0, int* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_000ec7e4(char* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_000ec8f4(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" int fn_000ec978(S* s) { fn_000e9958((Q*)s, 0); Q* q = &s->q; ((S2*)s)->on = 1; while (q->n > 0) { int x; stub_000ec598(q, &x); stub_000ec7e4(s->x, x); } stub_000ec8f4(s); fn_000e98e4((Q*)s); return 0; }
