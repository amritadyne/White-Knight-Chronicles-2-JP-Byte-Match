#include "wkc2.h"
typedef long long s64; union Du_00a921c4 { u64 u; struct { u32 a, b; } s; }; struct Jq_00a921c4 { char h[48]; Du_00a921c4 fl[2122]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228; } __attribute__((aligned(128)));
extern char g_012ffb80_[]; extern char g_00002508_[];
extern "C" { static void __attribute__((noinline)) stub_00a90180(void*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00a91cf0(void*, int, u16, int, int, int, int, int, u64) { __asm__ volatile ("" : : : "memory"); } }
void f_00a921c4(Jq_00a921c4* q, u64 a, int b, int c, int d) { stub_00a91cf0(q, (int)g_012ffb80_, ((u32)g_00002508_ + 15) >> 4, 0, 0, 0, 0, d, a); q->fl[q->m_17024 * 16 + 88].u = b; q->fl[q->m_17024 * 16 + 89].u = c; stub_00a90180(q); }
// as ._Z10f_00a921c4P11Jq_00a921c4yiii 00a921c4
