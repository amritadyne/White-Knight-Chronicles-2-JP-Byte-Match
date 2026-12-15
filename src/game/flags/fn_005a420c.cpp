#include "wkc2.h"

extern "C" {

int fn_005744dc(void*, u16);
int fn_00574950(void*, u16);
static int __attribute__((noinline)) stub_005a3e3c(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

void fn_005a420c(int a0, void* a1) {
    int t0;
    int t1;
    int v0;
    int v2;
    if ((int)(a1) != (int)(0)) {
        t0 = fn_00574950((void*)(a1), (u16)((u16)a0));
        t1 = fn_005744dc((void*)(a1), (u16)((u16)a0));
        v0 = (int)(t1);
        v2 = (int)(t0);
    } else {
        v0 = (int)(0);
        v2 = (int)(0);
    }
    stub_005a3e3c((void*)(v2), (void*)(v0));
}

}
