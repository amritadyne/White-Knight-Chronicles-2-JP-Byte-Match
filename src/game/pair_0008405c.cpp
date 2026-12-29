#include "wkc2.h"
struct S { u32 k0; void* hd4; void* k8; u32 k12; u32 a16[8]; void* k48; char p[16]; void* k68; };
extern "C" static u8 __attribute__((noinline)) stub_00081edc(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_000822c4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00082298(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
struct Bk { void* own; u32 k4, k8; u32 r : 29; u32 f : 1; u32 b : 1; u32 a : 1; }; struct Nd { Nd* pv; Nd* nx; u32 l, k12; Bk d; }; 
extern "C" static int __attribute__((noinline)) stub_000837ec(S* p0, u8 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static int __attribute__((noinline)) stub_00083e0c(S* p0, u8 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
inline Nd* fnd(S* s) { bool u = 0, v = 0; Nd* n = (Nd*)s->hd4; for (; n; n = n->nx) { Bk* b = &n->d; if (b->b && b->own) { if (b->a) v = 1; else u = 1; if (u && v) break; } } return n; }
extern "C" int fn_0008405c(S* s) { if (stub_00081edc(s)) return 0; stub_000822c4(s); bool f = fnd(s) == 0; bool a = 1, b = 1; int n = 0; for (;;) { if (a) { int r = stub_000837ec(s, f); n += r; if (b) { a = r > 0; int q = stub_00083e0c(s, f); n += q; b = q > 0; continue; } } else a = 1; b = 1; if (f) break; f = 1; } stub_00082298(s); return n > 0; }
