#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00424510(int p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

int fn_004247f4(int a0) {
    int t0;
    int t1;
    int t2;
    t0 = stub_00424510((int)(a0), (u32)(2118739753));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        return (int)(1);
    }
    t1 = stub_00424510((int)(a0), (u32)(1283392939));
    if ((int)((u32)(t1) & 0xff) != (int)(0)) {
        return (int)(1);
    }
    t2 = stub_00424510((int)(a0), (u32)(54432620));
    return (int)((int)((u32)(t2) & 0xff));
}

}
