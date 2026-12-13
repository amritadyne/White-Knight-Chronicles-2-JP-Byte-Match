#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_001cf00c(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void __attribute__((noinline)) stub_001cf0cc(int p0, void* p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

void fn_001cf14c(int a0, void* a1) {
    int t0;
    int v0;
    t0 = stub_001cf00c((int)(a0));
    if ((int)(t0) != (int)(0)) {
        for (v0 = 0; v0 < 5; v0++) {
            stub_001cf0cc((int)(a0), (void*)((int)(v0) * 1), (u32)(FIELD(u32, (char*)a1 + (int)(v0) * 4, 0)));
        }
    }
}

}
