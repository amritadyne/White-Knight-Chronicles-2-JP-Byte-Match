#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
 
extern "C" {

static void* __attribute__((noinline)) stub_004674b0(S* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } static void* __attribute__((noinline)) stub_004672ac(S* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } static void* __attribute__((noinline)) stub_0046710c(S* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } static void* __attribute__((noinline)) stub_00466ecc(S* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" S* fn_00467658(S* s, int a1) { char* t0; char* t1; char* t2; if (S* r = (S*)((char*)(stub_004674b0(s, (int)(a1), 0)))) return r; if (S* r = (S*)((char*)(stub_004672ac(s, (int)(a1), 0)))) return r; if (S* r = (S*)((char*)(stub_0046710c(s, (int)(a1), 0)))) return r; if (S* r = (S*)((void*)(stub_00466ecc(s, (int)(a1), 0)))) return r; return 0; }
}
