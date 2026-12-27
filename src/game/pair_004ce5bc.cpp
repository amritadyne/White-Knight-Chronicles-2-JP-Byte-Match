#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_004ce2c8() { __asm__ volatile ("" : : ); } } struct E { char p[4]; u8 a, b; char q[206]; }; struct G { char p[112]; E e[14]; char q[164]; u16 n; E* cur() { return &e[n - 1]; } }; struct GG { int z; G* g; }; extern GG g_004ce5bc_0;
extern "C" int fn_004ce5bc() { stub_004ce2c8(); G* g = g_004ce5bc_0.g; g->e[g->n - 1].b = 1; return 1; }
