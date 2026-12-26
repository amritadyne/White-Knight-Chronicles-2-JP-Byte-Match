#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" void fn_0002b8ec(K, void*, u32);
inline void F1(K& k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
inline void F2(const K& k, void*& p, u32 n) { F1((K&)k, p, n); }
struct V { void* p; u16 n; K k; 
void Reset() { p = 0; n = 0; k = K(2); } };
extern "C" void stub_0041fed0(void*, int) __attribute__((noinline)); extern "C" void stub_0041fed0(void*, int) { asm(""); }
struct A { int a, b; V* v; };
extern "C" int fn_0041ffd0(A* a) { int r = 0; if (a->v && a->v->p) { F2(a->v->k, a->v->p, a->v->n * 32); a->v->Reset(); stub_0041fed0(a, 0); r = 1; } return r; }
