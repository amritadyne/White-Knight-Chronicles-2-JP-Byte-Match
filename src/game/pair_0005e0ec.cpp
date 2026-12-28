#include "wkc2.h"
struct E { void* p; u32 z; u16 n; }; struct Li { u16 h; u16 y; u32 z[2]; E** a; E* get(u16 i) { return i ? &(*a)[i - 1] : 0; } }; struct S { char p[36]; Li l; }; extern "C" static void __attribute__((noinline)) stub_0005df80(S* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" void fn_0005e0ec(S* s, void* a, int k) {  Li* l = &s->l; int i = 0; for (E* e = l->get(l->h); e; e = l->get(e->n)) { void* he0_ = e->p; bool hit = (short)k == -1 || (u16)i == (u16)k; i++; if (he0_ && hit) stub_0005df80(s, he0_, a); }  }
}
