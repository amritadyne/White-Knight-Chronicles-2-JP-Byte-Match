#include "wkc2.h"
struct PI { void* p; operator u32() const { return (u32)p; } void operator=(u32 x) { p = (void*)x; } };
struct R { u32 z; PI k; }; struct S { char p[304]; char t[4008]; int ar[16]; char q[4]; int a, b; u32 z[2]; u32 f; char r[120]; u64 y : 9; u64 on : 1; u64 w : 54; char u[244]; int k; }; extern "C" { R* fn_00bc8a10(void*, int); void fn_00bc80e0(void*, u32, int); } extern "C" static void __attribute__((noinline)) stub_008425f8(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00842a60(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00840f54(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_00843080(S* s) { if (!s->b || !s->a) return; stub_008425f8(s); s->on = 0; int* q = s->ar; for (int i = 0; i < 16; i++, q++) { R* r = fn_00bc8a10(s->t, *q); if (r && r->k) { if (s->k == i) fn_00bc80e0(s->t, r->k, 5); else fn_00bc80e0(s->t, r->k, 1); } } s->f &= ~8; stub_00842a60(s); stub_00840f54(s); }
}
