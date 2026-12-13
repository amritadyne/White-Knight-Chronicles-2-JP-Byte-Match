#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a4957c(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void* __attribute__((noinline)) stub_00a4a400(void) { void* r; __asm__ volatile ("" : "=r"(r)); return r; }
static void __attribute__((noinline)) stub_00a4a448(void) { __asm__ volatile (""); }

void* fn_00a4a724(void* a0) {
    void* t0;
    void* t1;
    int t2;
    int v1;
    t0 = stub_00a4a400();
    if ((int)(t0) != (int)(0)) {
        return (void*)(t0);
    }
    t1 = stub_00a4957c((void*)(a0));
    if ((int)(t1) != (int)(0)) {
        t2 = ((int (*)(u32, int, int, int))(FIELD(u32, t1, 148)))((u32)(FIELD(u32, t1, 120)), (int)(0), (int)(0), (int)(43));
        v1 = (int)(t2);
    } else {
        v1 = (int)(2);
    }
    stub_00a4a448();
    return (void*)(v1);
}

}
