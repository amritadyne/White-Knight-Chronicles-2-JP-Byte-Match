#include "wkc2.h"
struct F3 { u32 t : 12; u32 on : 1; u32 r : 19; }; struct R { char z[44]; F3 f; }; struct N { R* r; int z; u16 n; u16 z1; }; struct T { N* n; }; struct G { u16 h; char z[10]; T* t; }; struct X { char z[16]; G g; };
extern "C" { static X* __attribute__((noinline)) stub_0004ccf0(void* a0, const char* a1, const char* a2) { X* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_00048e0c(void* a0, u32 a1, const char* a2, const char* a3) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_0004b5cc(X* a0, R* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
inline N* at(G* x, u32 i) { return i ? &x->t->n[i - 1] : 0; }
extern "C" void fn_0004d2c4(void* s, const char* a, const char* b, const char* c, const char* d) { if (!c) return; X* x = stub_0004ccf0(s, a, b); if (!x) return; G* g = &x->g; again: for (N* n = at(g, g->h); n; n = at(g, n->n)) { R* r = n->r; if (!stub_00048e0c(s, r->f.t, c, d)) { stub_0004b5cc(x, r); goto again; } } }
