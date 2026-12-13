#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00431834(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00431c98(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

int fn_00431ca8(int a0) {
    int t0;
    int t1;
    int v6;
    t0 = stub_00431834((int)(a0));
    if ((int)(t0) != (int)(2994339158)) {
        t1 = stub_00431c98((int)(a0));
        if ((int)((u32)(t1) & 0xff) != (int)(4)) {
            if ((int)(t0) != (int)(1014078945)) {
                if ((int)(t0) != (int)(3531603149)) {
                    if ((int)(t0) == (int)(1276864878)) {
                    } else {
                        return (int)((int)((u32)(__builtin_abs((int)((u32)((u32)(t0) ^ 0x4b760000) ^ 0xad77)) + -1) >> 31));
                    }
                }
            }
        }
        v6 = (int)(1);
    } else {
        v6 = (int)(0);
    }
    return (int)(v6);
}

}
