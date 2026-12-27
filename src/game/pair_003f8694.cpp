#include "wkc2.h"
struct R { char z[20]; u32 key; char z1[104]; u32 f128; char z2[20]; }; struct P { char z0[23120]; R e[101]; char z[0]; u16 n; }; struct S { int z; P* p; };
extern "C" {
static R* __attribute__((noinline)) stub_003f7eb8(S* a0, R* a1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static void __attribute__((noinline)) stub_003f85cc(R* a0, R* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); }
static void __attribute__((noinline)) stub_003f6290(R* a0, u32 a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); }
static void __attribute__((noinline)) stub_003f63e8(R* a0, u32 a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); }
static void __attribute__((noinline)) stub_003f6354(R* a0, u32 a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); }
extern "C" R* fn_003f8694(S* s, R* r, u32 a, u32 b, u32 c, u32 d) { if (!r) return 0; if (!s->p) return 0; if (s->p->n >= 100) return 0; if (stub_003f7eb8(s, r)) return 0; R* e = &s->p->e[s->p->n]; stub_003f85cc(e, r); stub_003f6290(e, a); stub_003f63e8(e, b); stub_003f6354(e, c); e->f128 = d; u16 n = ++s->p->n; int lo = 0; int hi = n - 1; u8 sw; do { sw = false; { R* x = &s->p->e[lo]; R* y = x + 1; for (int i = lo + 1; i <= hi; i++) { if (x->key >= y->key) { R t; __builtin_memcpy(&t, x, 152); __builtin_memcpy(x, y, 152); __builtin_memcpy(y, &t, 152); sw = true; } x = y; y++; } } if (!sw) break; hi--; sw = false; { R* x = &s->p->e[hi]; R* y = x - 1; for (int j = hi - 1; j >= lo; j--) { if (y->key >= x->key) { R t; __builtin_memcpy(&t, y, 152); __builtin_memcpy(y, x, 152); __builtin_memcpy(x, &t, 152); sw = true; } x = y; y--; } } lo++; } while (sw); return stub_003f7eb8(s, r); } }

