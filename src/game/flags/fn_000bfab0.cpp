#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_000beb50(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void __attribute__((noinline)) stub_000bfa98(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_000bfab0_a0 {
    char pad_0[28];
    u32 f_1c;
    u32 f_20;
    u32 f_24;
    u32 f_28;
};
int fn_000bfab0(unk_000bfab0_a0* a0) {
    int t0;
    u32 v0;
    int v11;
    u32 v12;
    t0 = stub_000beb50((void*)(a0));
    a0->f_28 = (u32)(0);
    a0->f_24 = (u32)(0);
    if ((int)(a0->f_1c) != (int)(0)) {
        if ((int)(a0->f_20) != (int)(0)) {
            v0 = (u32)(a0->f_20);
            v11 = (int)(0);
            v12 = (u32)(a0->f_1c);
            do {
                stub_000bfa98((void*)(v12));
                v0 = (u32)(a0->f_20);
                v11 = (int)(v11 + 1);
                v12 = (u32)((char*)v12 + 64);
            } while ((u32)(v0) > (u32)(v11));
        }
    }
    return (int)(1);
}

}
