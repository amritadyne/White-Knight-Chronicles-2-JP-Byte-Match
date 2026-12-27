#include "wkc2.h"
#include "wkc2_vmath.h"
struct Q { char p[208]; vf4 v; }; struct T { Q* q; };
extern "C" { static T* __attribute__((noinline)) stub_0033721c(void* p0) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" int fn_0033728c(void* a, vf4* o) { T* t = stub_0033721c(a); if (t && t->q) { *o = t->q->v; return 1; } return 0; }
