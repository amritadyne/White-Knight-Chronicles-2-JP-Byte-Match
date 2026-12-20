#include "wkc2.h"

extern "C" {

int fn_000769b4(void*, void*, int, int, int, int);
static void* __attribute__((noinline)) stub_005dbb80(int p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern char g_005dbbd4_0[];
void* fn_005dbbd4(int a0) {
    void* t0;
    int t1;
    int v0;
    t0 = stub_005dbb80((int)(a0));
    if ((int)(t0) != (int)(0)) {
        t1 = fn_000769b4((void*)(g_005dbbd4_0), (void*)((char*)t0 + 64), (int)(0), (int)(-1), (int)(0), (int)(0));
        v0 = (int)(t1);
    } else {
        v0 = (int)(0);
    }
    return (void*)(v0);
}

}
