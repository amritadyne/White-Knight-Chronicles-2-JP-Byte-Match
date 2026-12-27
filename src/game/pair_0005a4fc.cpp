#include "wkc2.h"
#include "wkc2.h"
struct N { char z[52]; int h; N* par; N* ch; N* pv; N* nx; };
extern "C" { static N* __attribute__((noinline)) stub_00057c30(void* p0, void* p1, N* p2, N* p3, N* p4, int p5) { N* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00059608(void* p0, N* p1, N* p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } }
extern "C" { static N* __attribute__((noinline)) stub_00049160(N* p0) { N* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" void fn_0005a4fc(void* s, void* a, N* n, N* p, int k) { if (!n) return; N* r = 0; N* q = n; do { N* c = q; r = stub_00057c30(s, a, c, p, r, k); if (!r) return; stub_00059608(s, c, r, q->h); if (q->ch) fn_0005a4fc(s, a, q->ch, r, k); q = q->nx; } while (q); p->ch = stub_00049160(r); }
