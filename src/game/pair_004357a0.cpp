#include "wkc2.h"
struct E { int id; char p[76]; }; struct R { char p[14]; u16 n; E* e; }; struct S { char p[36]; bool on; }; extern "C" static R* __attribute__((noinline)) stub_004356a4(S* p0, void* p1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" static inline E* find(R* r, int id) { if (!r || !r->e) return 0; for (u16 i = 0; i < r->n; i++) if (r->e[i].id == id) return &r->e[i]; return 0; } E* fn_004357a0(S* s, void* k, int id) { if (!s->on) return 0; return find(stub_004356a4(s, k), id); }
}
