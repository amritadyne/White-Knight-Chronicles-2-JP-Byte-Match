#include "wkc2.h"
struct E { u32 a; char p[52]; u32 c; u32 z; u32 f; char q[8]; }; struct S { u32 z[2]; u32 h; u32 y; E* e; u32 x[2]; short n; }; extern "C" static void __attribute__((noinline)) stub_009949c4(E* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static u32 __attribute__((noinline)) stub_009945f4(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" E* fn_00994a20(S* s) { short n = s->n; E* e = s->e; for (short i = 0; i < n; i++, e++) if (!(e->f & 1)) { stub_009949c4(e); e->a = s->h; e->f |= 1; e->c = stub_009945f4(s); return e; } return 0; }
}
