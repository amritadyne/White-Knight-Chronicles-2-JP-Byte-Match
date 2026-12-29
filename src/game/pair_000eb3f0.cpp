#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
extern "C" { void fn_000e956c(u32, int); void fn_000e9538(u32); void fn_000e950c(u32, int); void fn_000e94b0(u32); u32 fn_000e6c3c(u32); int fn_00bc4a20(const char*, u64, ...); }
extern "C" NI void stub_000eb0b4(void* a) { __asm__("":::"memory"); }
extern "C" NI void stub_000eb108(void* a) { __asm__("":::"memory"); }
struct S { char p[16]; int e; u32 f; void* o; char q[29]; bool b; int n; void lk() { fn_000e956c((u32)this, 0); } void ul() { fn_000e9538((u32)this); } void wt() { fn_000e950c((u32)this, 0); } void sg() { fn_000e94b0((u32)this); } bool run() { return (fn_000e6c3c(f) & 1) && e == -5; } }; extern "C" { extern const char g_011b3368[], g_011c43c8[], g_011c4390[]; int fn_000eb3f0(void*, int k, int e, void* d) { S* s = (S*)d; s->lk(); switch (k) { case 0: if (e) fn_00bc4a20(g_011c4390, (u64)g_011b3368 + 16); s->b = 1; s->n++; break; case 1: stub_000eb0b4(s->o); break; case 2: stub_000eb108(s->o); s->e = 0; break; case 3: fn_00bc4a20(g_011c43c8, (u64)g_011b3368 + 16, (s64)e); s->e = -2; break; } s->sg(); s->ul(); return 0; } }