#include "wkc2.h"
extern "C" {


static void* __attribute__((noinline,pure)) stub_005a28fc(void) { void* r; __asm__ volatile ("" : "=r"(r)); return r; }
static int __attribute__((noinline,pure)) stub_005a3a98(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct marr_005a3b10_0 { char pad[564]; struct { float v; } arr[1]; };
extern "C" float fn_005a3b10(void* a0) {
    void* t0;
    int t1;
    t0 = stub_005a28fc();
    t1 = stub_005a3a98((void*)(a0));
    return (float)((((marr_005a3b10_0*)(t0))->arr[(t1)].v));
}
}
