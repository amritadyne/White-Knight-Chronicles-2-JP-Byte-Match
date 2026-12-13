#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a799c0(int p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern char g_00a79e00_0[];
void* fn_00a79e00(int a0, int a1) {
    void* t0;
    int v0;
    t0 = stub_00a799c0((int)(a0), (void*)(g_00a79e00_0));
    if ((int)(t0) != (int)(0)) {
        v0 = (int)((int)((int)((int)(a1) + (int)(FIELD(u32, t0, 56))) - (int)((int)((int)((int)(a1) + (int)(FIELD(u32, t0, 56))) / (int)(FIELD(u32, t0, 44))) * (int)(FIELD(u32, t0, 44)))) + (int)(FIELD(u32, t0, 40)));
    } else {
        v0 = (int)(0);
    }
    return (void*)(v0);
}

}
