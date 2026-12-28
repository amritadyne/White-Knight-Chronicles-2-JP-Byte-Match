#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
 
extern "C" {

static void* __attribute__((noinline)) stub_00310434(S* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } static int __attribute__((noinline)) stub_00311e9c(S* p0, u32 p1, u32 p2, u32 p3, u32 p4, float p5) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "f"(p5)); return r; }
extern "C" void fn_003120f0(S* s, void* a1, int a2, void* a3, void* a4, float f0) { char* t0;  u32 r_;   t0 = (char*)(stub_00310434(s, (int)(a2), 2)); switch ((int)(t0)) { case 0:  break; default:  { r_ = (u32)((u32)(t0)); goto out_; }  break; } r_ = (u32)((u32)(stub_00310434(s, (int)(a2), 1))); out_: stub_00311e9c(s, (u32)(a1), (u32)r_, (u32)(a3), (u32)(a4), float(f0));    }
}
