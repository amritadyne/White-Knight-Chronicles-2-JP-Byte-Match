// flags -O2
#include "wkc2.h"

extern "C" {

static u32 __attribute__((noinline)) stub_004132c4(u32 p0, int p1) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

int fn_0041af2c(int a0) {
    int t0;
    int v0;
    int v2;
    t0 = stub_004132c4((int)(a0), (int)(0));
    v2 = (int)(t0);
    for (v0 = 0; v0 < 512; v0++) {
        if ((int)(FIELD(u32, v2, 0)) == (int)(0)) {
            v2 = (int)((char*)v2 + 4);
            break;
        }
        v2 = (int)((char*)v2 + 4);
    }
    return (int)((int)(v0) * 1);
}

}
