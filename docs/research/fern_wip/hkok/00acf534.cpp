extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct T { u32 z[90]; u32 w360; }; struct Op { u32 z[12]; u32 fl; u32 z2[3]; int ty; u32 z3[22]; T* t; }; struct U { u16 a, b; };
struct S_ { u32 z[2]; T* t; };
extern "C" bool fn_00c5f30c(S_*);
extern "C" int fn_00ae2938(S_*, u64, u8, u32);
int f(T* t, U u, S_* s, u64 a, u8 b, u32 c) { if (unlikely(!fn_00c5f30c(s)) || unlikely(s->t != t)) return 0x80010706; return fn_00ae2938(s, a, b, c); }
// as ._Z1fP1T1UP2S_yhj 00acf534
