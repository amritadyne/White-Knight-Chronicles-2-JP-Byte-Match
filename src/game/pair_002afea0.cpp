#include "wkc2.h"
struct M { void* z[2]; void* a; }; extern M* g_014fae3c; struct S { char p[16]; int n; void** l; }; extern "C" { static bool __attribute__((noinline)) stub_002af588(void* a0, void* a1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
static inline u32 cnt(void* a, S* s) { u32 r = 0; if (a) { int n = s->n; void** l = s->l; for (int i = 0; i != n; i++) if (stub_002af588(a, *l++)) r++; } return r; }
extern "C" u32 fn_002afea0(S* s) { return cnt(g_014fae3c->a, s); }
