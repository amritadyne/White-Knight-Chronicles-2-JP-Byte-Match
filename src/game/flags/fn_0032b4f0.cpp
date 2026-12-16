#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0032b4c4(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_0032b4d4(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

int fn_0032b4f0(int a0) {
    int t0;
    int t1;
    t0 = stub_0032b4c4((int)(a0));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        return (int)(1);
    }
    t1 = stub_0032b4d4((int)(a0));
    return (int)((int)((u32)(t1) & 0xff));
}

}
