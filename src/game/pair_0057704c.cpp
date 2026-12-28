#include "wkc2.h"
struct E { char p[12]; u8 k; char q[15]; }; struct Q { char p[17972]; E e[9]; }; struct S { Q* q; }; extern "C" static int __attribute__((noinline)) stub_00571254(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_0057704c(S* s) { E* e = s->q->e; int n = stub_00571254(s); for (int i = 4; i < 8; i++) { u8 k = 1 << i; bool f = false; for (int j = 0; j != n; j++, e++) if (e->k == k) { f = true; break; } if (!f) return k; } return 0; }
}
