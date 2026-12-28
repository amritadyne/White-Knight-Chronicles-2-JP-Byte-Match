#include "wkc2.h"
struct Ss { char z[132]; int m_132; char y[1036]; int m_1172; }; extern u32 g_0141abd0_[];
static u32 __attribute__((noinline)) stub_00a31fb8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a3224c(Ss*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(int s_) { Ss* s = (Ss*)s_; if (s->m_132) { u32 n = g_0141abd0_[0]; if (n <= 2) { g_0141abd0_[0] = n + 1; if (stub_00a31fb8(n + 1) == 0) return; } } stub_00a3224c((Ss*)s_); }
// as ._Z1fi 00a3232c
