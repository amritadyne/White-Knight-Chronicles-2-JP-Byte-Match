#include "wkc2.h"

extern "C" {

void* fn_000769b4(void*, void*, int, int, int, int);
static void __attribute__((noinline)) stub_0040b9d0(void* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern char g_0040f4c4_0[];
void fn_0040f4c4(void* a0, void* a1, void* a2) {
    void* t0;
    void* t1;
    t0 = fn_000769b4((void*)(g_0040f4c4_0), (void*)(a1), (int)(0), (int)(-1), (int)(0), (int)(0));
    t1 = fn_000769b4((void*)(g_0040f4c4_0), (void*)(a2), (int)(0), (int)(-1), (int)(0), (int)(0));
    stub_0040b9d0((void*)(a0), (void*)(t0), (void*)(t1));
}


static void __attribute__((noinline)) stub_0040ba44(void* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern char g_0040f430_0[];
void fn_0040f430(void* a0, void* a1, void* a2) {
    void* t0;
    void* t1;
    t0 = fn_000769b4((void*)(g_0040f430_0), (void*)(a1), (int)(0), (int)(-1), (int)(0), (int)(0));
    t1 = fn_000769b4((void*)(g_0040f430_0), (void*)(a2), (int)(0), (int)(-1), (int)(0), (int)(0));
    stub_0040ba44((void*)(a0), (void*)(t0), (void*)(t1));
}

}
