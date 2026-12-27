#include "wkc2.h"
struct P { char p[44]; u32 k; }; struct Q { P* p; }; struct R { Q* q; }; struct S { char p[132]; R* r; };extern "C" { static void __attribute__((noinline)) stub_0020b5d8(void* p0, void* p1, int p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } } extern "C" { static void* __attribute__((noinline)) stub_0020cb44(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void fn_0020d1f4(S* s, u32 t) { R* r = s->r; if (r && r->q->p->k == t) return; stub_0020b5d8(s, stub_0020cb44(s, (void*)t), 1, 0); }
