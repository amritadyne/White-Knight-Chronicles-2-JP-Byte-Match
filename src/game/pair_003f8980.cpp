#include "wkc2.h"
struct R { char z[20]; u32 key; char z1[128]; }; struct P { char z0[23120]; R e[101]; char z[0]; u16 n; }; struct S { int z; P* p; };
extern "C" {
static R* __attribute__((noinline)) stub_003f7eb8(S* a0, R* a1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static void __attribute__((noinline)) stub_003f85cc(R* a0, R* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); }
extern "C" R* fn_003f8980(S* s, R* r) { if (!r) return 0; if (!s->p) return 0; if (s->p->n >= 100) return 0; if (stub_003f7eb8(s, r)) return 0; stub_003f85cc(&s->p->e[s->p->n], r); u16 n = ++s->p->n; int lo = 0; int hi = n - 1; u8 sw; do { sw = false; { R* x = &s->p->e[lo]; R* y = x + 1; for (int i = lo + 1; i <= hi; i++) { if (x->key >= y->key) { R t; __builtin_memcpy(&t, x, 152); __builtin_memcpy(x, y, 152); __builtin_memcpy(y, &t, 152); sw = true; } x = y; y++; } } if (!sw) break; hi--; sw = false; { R* x = &s->p->e[hi]; R* y = x - 1; for (int j = hi - 1; j >= lo; j--) { if (y->key >= x->key) { R t; __builtin_memcpy(&t, y, 152); __builtin_memcpy(y, x, 152); __builtin_memcpy(x, &t, 152); sw = true; } x = y; y--; } } lo++; } while (sw); return stub_003f7eb8(s, r); } }
