#include "wkc2.h"
struct D { int z; u16 v[1]; }; struct E { int a, b; }; struct T { char q[216]; char* p; }; extern "C" u16 fn_005b0884(E*); extern "C" { static T* __attribute__((noinline)) stub_005aa354(void* p0) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" int fn_005ac3ec(E* a, int n, void* t) { T* x = stub_005aa354(t); D* p = (D*)(x->p - 36); for (int i = 0; i < n; i++) p->v[i] = fn_005b0884(&a[i]); return 1; }
