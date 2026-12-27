#include "wkc2.h"
struct Q { char z[288]; u8 on; char y[1239]; u64 f; }; struct S { char z[268]; Q* q; }; struct M { int a; int id; };
extern "C" { static void __attribute__((noinline)) stub_005c99e0(Q* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" { static void __attribute__((noinline)) stub_005ca498(Q* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" { static void __attribute__((noinline)) stub_005c9f18(Q* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" int fn_005caa80(S* s, M* m) { switch (m->id) { case 550: stub_005c99e0(s->q); stub_005ca498(s->q); break; case 551: s->q->on = 1; stub_005c9f18(s->q); s->q->f |= 0x4000000000000000ULL; break; } return 0; }
