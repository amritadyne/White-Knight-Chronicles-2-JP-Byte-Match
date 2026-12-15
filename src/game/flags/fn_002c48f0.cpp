#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_002c4220(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

struct unk_002c48f0_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual int vf2(int);
};
void fn_002c48f0(void* a0, int a1) {
    int t0;
    int v0;
    for (v0 = 0; v0 < 4; v0++) {
        if ((int)(FIELD(u32, (char*)a0 + (int)(v0) * 4, 12204)) != (int)(0)) {
            t0 = ((unk_002c48f0_vc0*)(FIELD(u32, (char*)a0 + (int)(v0) * 4, 12204)))->vf2((int)(a1));
        }
    }
    stub_002c4220((void*)(a0), (int)(a1));
}

}
