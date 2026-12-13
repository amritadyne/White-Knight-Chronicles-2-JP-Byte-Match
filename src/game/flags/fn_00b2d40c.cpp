#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00b2d138(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

void fn_00b2d40c(int a0, int a1, int a2) {
    int v11;
    int v12;
    if ((int)(a2) != (int)(0)) {
        v11 = (int)(0);
        v12 = (int)(a1);
        do {
            stub_00b2d138((void*)(v12));
            v11 = (int)(v11 + 1);
            v12 = (int)((char*)v12 + 76);
        } while ((int)(a2) != (int)(v11));
    }
}

}
