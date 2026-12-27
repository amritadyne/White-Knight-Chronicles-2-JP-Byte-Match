#include "wkc2.h"
struct E { int a, b; u32 f; }; struct S { char q[856016]; void* p; };extern "C" { static E* __attribute__((noinline)) stub_000f9420(void* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } extern "C" void fn_00152d90(void*, int);
extern "C" void fn_000fead4(S* s) { E* e = stub_000f9420(s, 36); if (e && s->p) { fn_00152d90(s->p, 0); e->f |= 4; } }
