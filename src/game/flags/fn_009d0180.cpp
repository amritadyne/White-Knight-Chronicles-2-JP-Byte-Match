#include "wkc2.h"

extern "C" {


struct unk_009d0180_a0 {
    char pad_0[4];
    u8 f_4;
};
int fn_009d0180(unk_009d0180_a0* a0, int a1) {
    int v2;
    if ((u32)(((u32*)(&a0->f_4))[1]) > (u32)(a1)) {
        v2 = (int)((u32)(-__builtin_abs((int)((u32)((u32)(FIELD(u32, (int)((int)((u32)(a1) << 2) + (int)((u32)(a1) << 4)) + (int)(((u32*)(&a0->f_4))[0]), 0)) ^ 0x1000000) ^ 0x1))) >> 31);
    } else {
        v2 = (int)(0);
    }
    return (int)(v2);
}

}
