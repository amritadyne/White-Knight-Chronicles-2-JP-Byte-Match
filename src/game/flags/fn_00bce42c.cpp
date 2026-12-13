#include "wkc2.h"

extern "C" {


struct unk_00bce42c_a0 {
    char pad_0[4];
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
};
void* fn_00bce42c(unk_00bce42c_a0* a0, int a1) {
    int v1;
    int v3;
    if ((u32)(a0->f_4) >= (u32)(a1)) {
        if ((u32)((int)((u32)(a1) << 3) + (int)(a0->f_8)) >= (u32)(a0->f_c)) {
            v1 = (int)((int)((int)((u32)(a1) << 3) + (int)(a0->f_8)) + (int)((int)(a0->f_10) - (int)(a0->f_c)));
        } else {
            v1 = (int)((int)((u32)(a1) << 3) + (int)(a0->f_8));
        }
        v3 = (int)(v1);
    } else {
        v3 = (int)(0);
    }
    return (void*)(v3);
}

}
