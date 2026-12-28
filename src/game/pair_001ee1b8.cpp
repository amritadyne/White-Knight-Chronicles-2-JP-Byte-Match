#include "wkc2.h"
struct E { char p[44]; }; struct M { char p[12]; u8 a; char q[48]; u8 n; char r[18]; u32 k; E e[48]; char t[5732]; u8 f; }; struct G { char p[64]; M* m; }; extern "C" extern G* g_001ee1b8_0; extern "C" static bool __attribute__((noinline)) stub_001eccbc(void* p0, int p1, E* p2, int p3, int p4) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }

extern "C" {
extern "C" int fn_001ee1b8(void* s, int a) { M* m = g_001ee1b8_0->m; if (!m) return 1; if (!m->k && !m->f) return 1; if (!m->a) return 1; if (m->n > 47) return 1; if (stub_001eccbc(s, a, &m->e[m->n], 0, 1)) m->n++; return 0; }
}
