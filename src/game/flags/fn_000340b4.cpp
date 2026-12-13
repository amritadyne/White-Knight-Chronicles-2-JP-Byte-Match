#include "wkc2.h"

extern "C" {

int fn_0002f4ac(void*, void*, int);
static void __attribute__((noinline)) stub_00033100(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_000340b4_a0 {
    u32 f_0;
    u32 f_4;
    char pad_8[4];
    u32 f_c;
    char pad_10[8];
    u32 f_18;
    char pad_1c[8];
    u8 f_24;
};
void fn_000340b4(unk_000340b4_a0* a0, int a1) {
    int t0;
    int t1;
    int t2;
    if ((int)(a0->f_0) != (int)(0)) {
        if ((int)(a1) != (int)(0)) {
            if ((int)(a0->f_c) != (int)(0)) {
                t0 = fn_0002f4ac((void*)(a0->f_0), (void*)(a0->f_c), (int)(0));
                a0->f_c = (u32)(0);
            }
            if ((int)(a0->f_18) != (int)(0)) {
                t1 = fn_0002f4ac((void*)(a0->f_0), (void*)(a0->f_18), (int)(0));
                a0->f_18 = (u32)(0);
            }
            if ((int)(a0->f_24) != (int)(0)) {
                if ((int)(a0->f_4) != (int)(0)) {
                    t2 = fn_0002f4ac((void*)(a0->f_0), (void*)(a0->f_4), (int)(0));
                    a0->f_4 = (u32)(0);
                }
            }
        }
    }
    stub_00033100((void*)(a0));
}

}
