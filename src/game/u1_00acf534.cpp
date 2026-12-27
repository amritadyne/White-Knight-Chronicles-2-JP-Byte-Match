extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct T_00acf534 { u32 z[90]; u32 w360; }; struct Op_00acf534 { u32 z[12]; u32 fl; u32 z2[3]; int ty; u32 z3[22]; T_00acf534* t; }; struct U_00acf534 { u16 a, b; };
struct S_00acf534 { u32 z[2]; T_00acf534* t; };
extern "C" bool fn_00c5f30c(S_00acf534*);
extern "C" int fn_00ae2938(S_00acf534*, u64, u8, u32);
int f_00acf534(T_00acf534* t, U_00acf534 u, S_00acf534* s, u64 a, u8 b, u32 c) { if (unlikely(!fn_00c5f30c(s)) || unlikely(s->t != t)) return 0x80010706; return fn_00ae2938(s, a, b, c); }
// as ._Z10f_00acf534P10T_00acf53410U_00acf534P10S_00acf534yhj 00acf534
