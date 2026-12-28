#include "wkc2.h"
struct PL { void* p; PL() {} PL(u32 x) : p((void*)x) {} operator u32() const { return (u32)p; } void operator=(u32 x) { p = (void*)x; } };
struct P { u32 a; u16 b, c; u32 z[2]; union { u32 w; u8 k; }; }; struct A1 { union { u32 a; u16 h; }; u32 b, c, d; }; struct S { char p[703820]; u32 a[4]; char q[11440]; u16 id; }; extern "C" void* fn_00bc2f30(void*, int, u32); extern "C" static u32 __attribute__((noinline)) stub_000f9420(S* p0, int p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static bool __attribute__((noinline)) stub_000faf54(S* p0, P* p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_000fc040(S* s, A1* a) { PL x = stub_000f9420(s, 39); if (x) return 0; P p = {0}; p.b = a->h; p.k = 39; p.a = a->b; p.c = 0; if (!stub_000faf54(s, &p)) return 0; s->a[0] = a->a; s->a[1] = a->b; s->a[2] = a->c; s->a[3] = a->d; s->id = x; fn_00bc2f30(s->q, 0, 11440); return 1; }
}
