#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00a7b310(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_00a7b310_a0 {
    char pad_0[2];
    u8 f_2;
    char pad_3[3];
    u16 f_6;
    char pad_8[8];
    u32 f_10;
};
void fn_00a7b310(unk_00a7b310_a0* a0) {
    u32 v11;
    a0->f_6 = (u16)(0);
    a0->f_2 = (u8)(0);
    if ((int)(a0->f_10) != (int)(0)) {
        v11 = (u32)(a0->f_10);
        do {
            stub_00a7b310((void*)(v11));
            v11 = (u32)(FIELD(u32, v11, 12));
        } while ((int)(v11) != (int)(0));
    }
}

}
