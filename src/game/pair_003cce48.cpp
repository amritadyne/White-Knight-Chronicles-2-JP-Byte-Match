#include "wkc2.h"
struct E { int k; u32 v; }; struct R { char p[3840]; E e[384]; }; struct S { u32 z; R* r; }; struct O { char p[38]; u16 n; }; extern "C" static O* __attribute__((noinline)) stub_003ccdd0(E* p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_003cce48(S* s) { u32 n = 0; if (s->r) for (u32 i = 0; i < 384; i++) { if (s->r->e[i].k != -1) { O* o = stub_003ccdd0(&s->r->e[i]); if (o) n += o->n; } } return n; }
}
