#include "wkc2.h"
#include "wkc2.h"
extern "C" void fn_00be71bc(void*); struct Bs { u16 w[64]; void set(u32 n) { if (n > 1023) fn_00be71bc(this); w[n >> 4] |= 1 << (n & 15); } }; struct S { char p0[856880]; Bs b; u32 mx[16]; };
extern "C" void fn_0011adec(S* s, u32 a, u32 b, u32 c) { s->b.set(a * 64 + b); if (s->mx[b] < c) s->mx[b] = c; }
