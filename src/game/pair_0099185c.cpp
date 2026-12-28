#include "wkc2.h"
struct E { char p[16]; u32 r : 30; u32 b : 1; u32 a : 1; void* o; char q[12]; }; struct F { char p[16]; u32 f; void* o; char q[12]; }; struct S { u32 n, z; F* e; char p[48]; u32 h; }; extern "C" static void __attribute__((noinline)) stub_00991838(F* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" F* fn_0099185c(S* s) { F* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (!(e->f & 1) && !(e->f & 2)) { stub_00991838(e); e->o = &s->h; return e; } return 0; }
}
