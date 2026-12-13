#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00ae80e8(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
int fn_00bc8b30(u32);

struct unk_00ae8130_a0 {
    char pad_0[40];
    u32 f_28;
    u32 f_2c;
    u32 f_30;
    u32 f_34;
};
int fn_00ae8130(unk_00ae8130_a0* a0, int a1) {
    int t1;
    stub_00ae80e8((void*)(a0));
    t1 = fn_00bc8b30((u32)((u32)((int)((u32)(a1) << 3) - (int)((u32)(a1) << 1)) & 0xfffffffe));
    a0->f_34 = (u32)(0);
    a0->f_30 = (u32)((int)((u32)(a1) << 3) - (int)((u32)(a1) << 1));
    a0->f_28 = (u32)(1);
    a0->f_2c = (u32)(t1);
    return (int)(t1);
}

}
