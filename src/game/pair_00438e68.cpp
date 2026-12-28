#include "wkc2.h"
struct E { u32 k, v; }; struct TB { u32 z[2]; u8 n; char q[3]; E* e; }; extern "C" static TB* __attribute__((noinline)) stub_00438d48(void* p0, int p1, int p2) { TB* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" u32 fn_00438e68(void* s, int a, int b, u32 k) { TB* t = stub_00438d48(s, a, b); if (t) { E* e = t->e; u32 n = t->n; for (u16 i = 0; i < n; i++, e++) if (e->k == k) return e->v; } return 0; }
}
