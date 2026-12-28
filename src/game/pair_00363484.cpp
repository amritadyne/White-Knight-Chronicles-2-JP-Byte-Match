#include "wkc2.h"
struct M { int k; u32 z; float t; }; struct R { u8 a0, a1; u32 a4; u32 z[9]; u32 a44; }; struct S1b { char p[296]; void* o; }; struct S { u32 z[2]; S1b* s; }; extern "C" { void fn_00412bd0(void*, int, float); R* fn_00412db0(void*, int); void fn_004171cc(void*, float); } extern "C" static int __attribute__((noinline)) stub_00362cd4(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00363484(S* s, M* m) { if (m->k != 2) return; if (!stub_00362cd4(s)) return; void* o = s->s->o; if (!o) return; fn_00412bd0(o, 0, m->t); fn_00412bd0(o, 13, m->t); fn_00412bd0(o, 14, m->t); fn_00412bd0(o, 3, m->t); R* r = fn_00412db0(o, 3); if (r) { r->a1 = 0; if (r->a4 <= r->a44) r->a1 = 1; } fn_004171cc(o, m->t); }
}
