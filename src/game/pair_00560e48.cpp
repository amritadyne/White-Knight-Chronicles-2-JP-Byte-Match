#include "wkc2.h"
extern "C" { void fn_00556538(void*); void fn_00556554(void*); bool fn_0055b318(void*); } struct Q { void* a; u32 b; u16 c; Q() { fn_00556538(this); } ~Q() { fn_00556554(this); } }; struct O { void* a; u32 b; u16 c; void set(void* x, u32 y, u16 z) { a = x; b = y; c = z; } }; struct S { char p[24]; u32 v; };
extern "C" {
extern "C" bool fn_00560e48(S* s, O* __restrict__ o, u32 i) { u32 v = s->v; if (i > 39) return false; Q q; o->a = s; o->b = v; q.b = o->b; q.c = o->c; o->c = i; q.c = o->c; q.a = o->a; return fn_0055b318(&q); }
}
