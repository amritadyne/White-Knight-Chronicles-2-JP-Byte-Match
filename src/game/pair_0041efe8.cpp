#include "wkc2.h"
struct R { int z; u32 k; }; struct B { char p[228]; void* x; char q[32]; void* y; }; struct A { int z[2]; B* b; }; struct G { char p[108]; A* a; };
extern G* g_014a54b8; extern "C" R* fn_004a7774(void*, void*); extern "C" void fn_003db508(void*, u32, u8); 
extern "C" void fn_0041efe8(void* s, u8 b, void* c) { A* a = g_014a54b8->a; if (a) { B* q = a->b; if (q) { void* x = q->x; void* y = q->y; if (x && y) fn_003db508(y, fn_004a7774(x, c)->k, b); } } }
