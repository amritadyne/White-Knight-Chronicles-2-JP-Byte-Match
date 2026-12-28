#include "wkc2.h"
struct E { char p[20]; void* o; char q[12]; }; struct S { u32 n, z; E* e; char p[48]; u32 h; }; enum Bo { NO, YES }; extern "C" { E* fn_00bccc50(u32*, u32, int); }extern "C" static void __attribute__((noinline)) stub_00991838(E* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00991b18(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" Bo fn_00991cd0(S* s, u32 n) { s->n = n; s->z = n * 36; E* p = fn_00bccc50(&s->h, n * 36 & ~3, 3); s->e = p; if (!p) { stub_00991b18(s); return NO; } for (u32 i = 0; i < s->n; i++, p++) { stub_00991838(p); p->o = &s->h; } return YES; }
}
