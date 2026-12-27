#include "wkc2.h"
static u32* __attribute__((noinline)) stub_00a40024(void*, int) { u32* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" u32* fn_00a40024(void*, int);
u32 f(u32** p) { if (!*p) { u32* q = fn_00a40024(p, 12); if (q) return 100; (*p)[2] = 0; (*p)[0] = 0; (*p)[1] = 0; return 0; } return 0xdac3; }
// as ._Z1fPPj 00a4516c
