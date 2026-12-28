#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
 
extern "C" {

static void* __attribute__((noinline)) stub_004681e4(S* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } static void* __attribute__((noinline)) stub_00468034(S* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" S* fn_004682e4(S* s, int a1) { char* t0; if (S* r = (S*)((char*)(stub_004681e4(s, (int)(a1), 0)))) return r; if (S* r = (S*)((void*)(stub_00468034(s, (int)(a1), 0)))) return r; return 0; }
}
