#include "wkc2.h"
struct M { char p[51916]; u32 f; char q[392]; u64 b : 1; u64 y : 63; }; struct E { u32 z; int k; }; struct S { char p[268]; M* m; }; extern "C" void fn_00bc8b00(S*, int, int, int, int, int); extern "C" static void __attribute__((noinline)) stub_0098a5a8(M* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_0098a63c(S* s, E* e) { int k = e->k; if (k == 403) { s->m->f |= 0x1000000; s->m->b = 1; } else if (k == 405) { s->m->f |= 0x2000000; s->m->b = 1; } else if (k == 401) { fn_00bc8b00(s, 2, 402, 0, 0, 5); stub_0098a5a8(s->m); } return 0; }
}
