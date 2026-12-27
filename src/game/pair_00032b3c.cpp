#include "wkc2.h"
struct E { int k; }; struct S { char p[96]; E* e; };extern "C" { static E* __attribute__((noinline)) stub_000304ec(S* p0, E* p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void fn_00032b3c(S* s) { E* e = s->e; while (e) { if (e->k == -1) break; e = stub_000304ec(s, e); } }
