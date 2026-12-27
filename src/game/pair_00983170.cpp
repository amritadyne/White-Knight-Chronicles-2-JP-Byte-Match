#include "wkc2.h"
#include "wkc2_vmath.h"
struct T { void* q; }; struct H { u32 k; }; extern "C" void fn_00bca6e0(void*, vf4*);
extern "C" { static T* __attribute__((noinline)) stub_00980458(void* p0, u32 p1) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" int fn_00983170(void* a, H* h, vf4 v) { T* t = stub_00980458(a, h->k); if (!t) return 0; void* q = t->q; if (!q) return 0; fn_00bca6e0(q, &v); return 1; }
