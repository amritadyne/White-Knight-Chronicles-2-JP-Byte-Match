#include "wkc2.h"
extern "C" {


static int __attribute__((noinline)) stub_004249d8(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_004249a8(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" int fn_00424a08(int a0) {
    int t0;
    int t1;
    t0 = stub_004249d8((int)(a0));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        return (int)(1);
    }
    t1 = stub_004249a8((int)(a0));
    return (int)((int)((u32)(t1) & 0xff));
}
}
