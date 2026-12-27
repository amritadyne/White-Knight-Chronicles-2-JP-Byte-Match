#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_00198328(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct E { char p[140]; }; struct A { E* e; u32 n; }; struct S { char p[8]; A a; };
extern "C" E* fn_001983c8(S* s) { u32 i = stub_00198328(s); A* a = &s->a; E* r = a->e; if (r) { if (a->n > i) return r + i; } return 0; }
