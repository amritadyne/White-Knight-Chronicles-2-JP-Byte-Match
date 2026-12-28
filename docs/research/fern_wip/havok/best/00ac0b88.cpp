#include "wkc2.h"
struct Oo { int z; }; struct Tt { Oo* m[2]; };
static void __attribute__((noinline)) stub_00ac0a48(void*, Oo*, void*) { __asm__ volatile ("" : : : "memory"); }
void f(void* p, Tt* s, void* c) { Oo** q = s->m; Oo** r = q; stub_00ac0a48(p, *r, c); s->m[0] = 0; r++; stub_00ac0a48(p, *r, c); *r = 0; }
// as ._Z1fPvP2TtS_ 00ac0b88
