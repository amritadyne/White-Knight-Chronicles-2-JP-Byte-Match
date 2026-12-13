#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_006a5744(int p0, short p1, float p2, float p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
static void __attribute__((noinline)) stub_006a5758(int p0, short p1, float p2, float p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }

void fn_006a576c(int a0) {
    int v0;
    for (v0 = 0; v0 < 4; v0++) {
        stub_006a5744((int)(a0), (short)(v0), (float)(0.0f), (float)(0.0f));
        stub_006a5758((int)(a0), (short)(v0), (float)(0.0f), (float)(0.0f));
    }
}

}
