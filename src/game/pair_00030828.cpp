#include "wkc2.h"
struct E { u32 f; }; struct S { char p[64]; E* e; };extern "C" { static E* __attribute__((noinline)) stub_0002e9e4(S* p0, E* p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" u32 fn_00030828(S* s) { u32 n = 0; for (E* e = s->e; e; e = stub_0002e9e4(s, e)) n += !(e->f & 1); return n; }
