#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
 
extern "C" {

static int __attribute__((noinline, pure)) stub_00010764(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } static int __attribute__((noinline)) stub_00010f6c(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" void fn_000110ac(S* s) { u32 t0; int t1; t0 = stub_00010764(s); t1 = stub_00010f6c(s); if (t1 < (FLD(u32, s, 91500))) { FLD(u32, s, 91500) = t1; return; } if ((t0 + (FLD(u32, s, 91500))) > t1) { return; } FLD(u32, s, 91500) = (t1 - t0) + 1; return; }
}
