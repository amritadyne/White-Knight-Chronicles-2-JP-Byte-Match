#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a799c0(int p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern char g_00a79d60_0[];
int fn_00a79d60(int a0) {
    void* t0;
    int v0;
    t0 = stub_00a799c0((int)(a0), (void*)(g_00a79d60_0));
    if ((int)(t0) != (int)(0)) {
        v0 = (int)((int)(FIELD(u32, t0, 44)) - (int)(FIELD(u32, t0, 64)));
    } else {
        v0 = (int)(0);
    }
    return (int)(v0);
}

}
