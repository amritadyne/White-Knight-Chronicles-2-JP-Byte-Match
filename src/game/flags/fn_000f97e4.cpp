#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_000f9420(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

int fn_000f97e4(int a0) {
    int t0;
    int t1;
    t0 = stub_000f9420((int)(a0), (int)(9));
    if ((int)(t0) != (int)(0)) {
        return (int)(1);
    }
    t1 = stub_000f9420((int)(a0), (int)(10));
    return (int)((int)((u32)(-__builtin_abs((int)(t1))) >> 31));
}

}
