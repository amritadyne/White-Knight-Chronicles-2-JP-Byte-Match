#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
extern "C" { void fn_000e956c(u32, int); void fn_000e9538(u32); void fn_000e950c(u32, int); void fn_000e94b0(u32); u32 fn_000e6c3c(u32); int fn_00bc4a20(const char*, ...); }
struct H { char a, b; }; struct S { char p[16]; int e; u32 f; char q[308]; H h; void lk() { fn_000e956c((u32)this, 0); } void ul() { fn_000e9538((u32)this); } void wt() { fn_000e950c((u32)this, 0); } void sg() { fn_000e94b0((u32)this); } bool run() { return (fn_000e6c3c(f) & 1) && e == -5; } }; extern "C" void fn_000eb1cc(S* s, H* o) { H* h = &s->h; s->lk(); if (!h->a) h->a = o->a; while (s->run() && !h->a) s->wt(); *o = *h; h->a = 0; s->ul(); }