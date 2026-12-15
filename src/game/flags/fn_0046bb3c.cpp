#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0046bb34(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_0046bb3c_a0 {
    char pad_0[4];
    u32 f_4;
};
void* fn_0046bb3c(unk_0046bb3c_a0* a0, int a1) {
    int t0;
    u32 v0;
    int v3;
    u32 v4;
    if ((int)(a0->f_4) == (int)(0)) {
        return (void*)(0);
    }
    v0 = (u32)(a0->f_4);
    t0 = stub_0046bb34((void*)(a0));
    v3 = (int)(0);
    v4 = (u32)(v0);
    while ((int)((u32)(v3) & 0xffff) != (int)((u32)(t0) & 0xffff)) {
        if ((int)(FIELD(u32, v4, 0)) == (int)(a1)) {
            return (void*)(v4);
        }
        v3 = (int)(v3 + 1);
        v4 = (u32)((char*)v4 + 28);
    }
    return (void*)(0);
}

}
