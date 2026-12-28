#include "wkc2.h"
struct N { N* nx; }; struct M { char p[44]; N* h; }; struct S2 { u32 z; M m; }; extern "C" static bool __attribute__((noinline)) stub_000be758(void* p0, M* p1, N* p2, N* p3) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

extern "C" {
extern "C" int fn_000be7f4(void* s, S2* t, int i) { if (!t) return 0; M* m = &t->m; N* p = 0; for (N* n = m->h; n; p = n, n = n->nx) { if (i-- == 0) return stub_000be758(s, m, n, p); } return 0; }
}
