#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_000886a8(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
int fn_00bdac24(void*, int);
int fn_00bdac60(void*, int, int);

struct unk_00088720_a0 {
    char pad_0[32];
    u32 f_20;
    u32 f_24;
    char pad_28[8];
    u32 f_30;
};
int fn_00088720(unk_00088720_a0* a0, void* a1, u32 a2, int a3) {
    int t1;
    int t2;
    u32 v0;
    stub_000886a8((void*)(a0));
    if ((int)(a1) != (int)(0)) {
        t1 = fn_00bdac24((void*)(a1), (int)(15));
        t2 = fn_00bdac60((void*)(a1), (int)((int)a2), (int)(15));
        if ((u32)(t1) < (u32)(t2)) {
            a0->f_20 = (u32)(t1);
            a0->f_24 = (u32)((int)(t2) - (int)(t1));
            v0 = (u32)((u32)(a0->f_30) & 0xfffffffc);
            a0->f_30 = (u32)((((u32)((((u32)(a0->f_30) << 30) | ((u32)(a0->f_30) >> 2)) & 0x7fffffff) << 2) | ((u32)((((u32)(a0->f_30) << 30) | ((u32)(a0->f_30) >> 2)) & 0x7fffffff) >> 30)) & 0xffffffff);
            if ((int)(a3) != (int)(0)) {
                a0->f_30 = (u32)((u32)(a0->f_30) | 0x1);
                return (int)(1);
            }
            a0->f_30 = (u32)(v0);
            return (int)(1);
        }
    }
    return (int)(0);
}

}
