#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_000e8a9c(int p0, u8 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
int fn_00bc4b20(int, int, int, int);

int fn_000e8d5c(int a0, int a1, int a2, int a3) {
    int t0;
    int t1;
    int v0;
    t0 = fn_00bc4b20((int)(a0), (int)(a1), (int)(a2), (int)(196608));
    if ((int)(t0) >= (int)(0)) {
        t1 = stub_000e8a9c((int)(a0), (u8)((u8)a3));
        v0 = (int)(t1);
    } else {
        v0 = (int)(t0);
    }
    return (int)(v0);
}

}
