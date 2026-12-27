#include "wkc2.h"
struct E { int a; u32 b; }; struct S { const char* n; char p[20]; u64 z : 32; bool a : 1; bool b : 1; u64 c : 30; }; struct B { char p[76]; void* x; }; struct A { int z[2]; B* b; }; struct G { char p[108]; A* a; };
extern G* g_014a54b8; extern "C" void* fn_00bc82c0(void*, u32, int); extern "C" { static E* __attribute__((noinline)) stub_0085214c(const char* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static void* __attribute__((noinline)) stub_008521e4(const char* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" void* fn_008522ac(S* s) { if (!s) return 0; if (!s->a || s->b) { E* e = stub_0085214c(s->n); if (e) return fn_00bc82c0(g_014a54b8->a->b->x, e->b, 1); } return stub_008521e4(s->n); }
