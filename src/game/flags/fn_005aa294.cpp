#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_005aa280(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_005aa294_a0 {
    char pad_0[8];
    u32 f_8;
};
void* fn_005aa294(unk_005aa294_a0* a0, int a1, int a2) {
    int t0;
    int v0;
    int v2;
    t0 = stub_005aa280((void*)(a0));
    if ((u32)((int)((u32)(a2) << 1) + (int)(a1)) <= (u32)(t0)) {
        v0 = (int)((int)(a2) * (int)((u32)(((int)(a2) + (int)(a0->f_8)) + -1) / (u32)(a2)));
        a0->f_8 = (u32)((int)(a1) + (int)((int)(a2) * (int)((u32)(((int)(a2) + (int)(a0->f_8)) + -1) / (u32)(a2))));
        v2 = (int)(v0);
    } else {
        v2 = (int)(0);
    }
    return (void*)(v2);
}

}
