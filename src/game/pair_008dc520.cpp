#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
 
extern "C" {
int fn_00bc8a60(S*); int fn_00bc8a70(void*, u32);
extern "C" static int __attribute__((noinline)) stub_008dbd58(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } extern "C" static void __attribute__((noinline)) stub_008dc424(S* p0) { __asm__ volatile ("" : : "r"(p0)); } extern "C" static void __attribute__((noinline)) stub_008dbd48(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" void fn_008dc520(S* s, void* a1) { int t1; int t2; int t6; fn_00bc8a60(s); t1 = (int)(stub_008dbd58(s)); if (t1 == -1) { stub_008dc424(s); stub_008dbd48(s, 0); } t2 = (int)(stub_008dbd58(s)); if (t2 != 1) { if (t2 != 2) { if (t2 != 3) { return; } { (fn_00bc8a70((void*)((char*)s + 368), (u32)(a1))); return; } } } return; }
}
