#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
 
extern "C" {

struct T { char p[20]; u16 a, b; char q[20]; u16 f; }; extern "C" static T* __attribute__((noinline)) stub_0004e8d0(S* p0, int p1, int p2, int p3) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
extern "C" void fn_0004f430(S* s, int a1, int a2, int a3, int a4) { T* t = stub_0004e8d0(s, a1, a2, a3); if (t) { switch (t->f & 7) { case 0: t->b = a4; break; } } return; }
}
