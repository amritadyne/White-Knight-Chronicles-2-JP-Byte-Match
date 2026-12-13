#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00593b04(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

void fn_00593b48(int a0, int a1) {
    int v0;
    for (v0 = 0; v0 < 16; v0++) {
        stub_00593b04((void*)((int)(a0) + (int)((u32)((int)(v0) * 1) << 1)), (void*)((int)(a1) + (int)((u32)((int)(v0) * 1) << 1)));
    }
}

}
