#include "wkc2.h"
struct Q { char p[124]; u8 a[104]; u8 b[104]; }; struct S { Q* q; }; extern "C" static int __attribute__((noinline)) stub_0056feb4(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_00576d8c(S* s) { int n = stub_0056feb4(s); for (int i = 0; i != n; i++) if (s->q->a[i] != s->q->b[i]) return 0; return 1; }
}
