#include "wkc2.h"
typedef long long s64; union Wa { s64 d[10]; u64 u[10]; }; struct Jb { char h[48]; Wa w; }; struct Jq { Jb jobs[133]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228; };
extern char g_012ffb80_[]; 
static void __attribute__((noinline)) stub_00a90180(void*) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a91cf0(void*, int, u16, int, int, int, int, int, int) { __asm__ volatile ("" : : : "memory"); }
extern char g_00002508_[];
void f(Jq* q, int a, int b, int c, int d) { stub_00a91cf0(q, (int)g_012ffb80_, ((u32)g_00002508_ + 15) >> 4, 0, 0, 0, 0, d, a); q->jobs[q->m_17024 + 5].w.d[8] = b; q->jobs[q->m_17024 + 5].w.d[9] = c; stub_00a90180(q); }
// as ._Z1fP2Jqiiii 00a921c4
