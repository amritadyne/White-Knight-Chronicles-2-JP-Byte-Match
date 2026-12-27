#include "wkc2.h"
struct E { int a[4]; }; struct S { int a, b; u32 n; E* e; };
extern "C" { static bool __attribute__((noinline)) stub_0043ecf8(S* a0, E* a1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" u32 fn_0043ee48(S* s) { u32 r = 0; if (s->e && s->n) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (stub_0043ecf8(s, e)) r++; } return r; }
