#include "wkc2.h"
struct R1 { u32 z; u16 w; }; struct S { char p[4332]; int st; char q[56]; void* r; void* d; short k; char w[190]; u32 h; }; struct G { char p[120]; void* m; }; extern "C" { extern G* g_007e6290_0; int fn_00035700(u32); void fn_00035734(u32, void**, u32*); void fn_00bc2ee0(void*, void*, u32); void* fn_000296a4(void*, int, u16, void*); void fn_00035ad4(u32); } extern "C" static int __attribute__((noinline)) stub_007e60c0(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static R1* __attribute__((noinline)) stub_007e573c(S* p0, u8 p1, short p2) { R1* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" int fn_007e6290(S* s) { void* m = g_007e6290_0->m; if (s->st != 1 || fn_00035700(s->h) != 6) return -1; void* p = 0; u32 n = 0; fn_00035734(s->h, &p, &n); fn_00bc2ee0(s->d, p, n); R1* r = stub_007e573c(s, stub_007e60c0(s) ^ 1, s->k); s->r = fn_000296a4(m, 14, r->w, s->d); fn_00035ad4(s->h); s->st = 2; s->h = -1; return 0; }
}
