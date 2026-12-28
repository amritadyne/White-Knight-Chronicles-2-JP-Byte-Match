#include "wkc2.h"
struct D { char p[36]; u32 k; }; struct N { N* pr; N* nx; D* d; }; struct S { char p[3076]; N* h; }; extern "C" static void __attribute__((noinline)) stub_0097fe24(D* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0097fe6c(N* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0097fe80(S* p0, N* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" int fn_0097fff4(S* s, u32 k) { N* x; for (N* n = s->h; n; n = x) { D* d = n->d; x = n->nx; if (d && d->k == k) { N* q = n->pr; if (!q) s->h = x; else q->nx = x; if (x) x->pr = q; stub_0097fe24(d); stub_0097fe6c(n); stub_0097fe80(s, n); return 1; } n = x; } return 0; }
}
