#include "wkc2.h"
struct N { u32 sz; N* a; N* prev; N* next; }; struct S { u32 z[8]; int n; u32 y[2]; int fr; u32 x[4]; N* h; N* t; }; extern "C" static void __attribute__((noinline)) stub_0002ecc4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_0002ede8(S* s, N* n, int k) { if (!n) return -1; if (n->prev) return -2; if (n->next) { n->next->prev = n->prev; s->t = n->next; } else { s->h = n->next; s->t = n->next; } s->fr = s->fr - (n->sz >> 4) - 16; if (k) stub_0002ecc4(s); s->n--; return 0; }
}
