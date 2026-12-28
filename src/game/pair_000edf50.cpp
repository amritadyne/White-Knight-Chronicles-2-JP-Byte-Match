#include "wkc2.h"
struct S { char p[56]; int h; int sz; char q[16]; int n; char b[4]; }; extern "C" { int fn_000e95d4(S*); int fn_000ea390(int, int, int); } extern "C" static int __attribute__((noinline)) stub_000edd6c(char* p0, int p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

extern "C" {
extern "C" int fn_000edf50(S* s) { s->n = 5; if (fn_000e95d4(s) < 0) return -2; if (stub_000edd6c(s->b, 1280, 720, 5) < 0) return -2; s->sz = 1386240; s->n = 5; s->h = fn_000ea390(128, 1386240, 4); if (s->h == 0) return -2; return 0; }
}
