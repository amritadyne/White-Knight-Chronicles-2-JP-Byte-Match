// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00a41a38(void*, void*, void*, int);
int fn_00bc80a0(void*, int, int);

struct unk_00a5ec70_a0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
    u32 f_20;
    u32 f_24;
    u32 f_28;
    u32 f_2c;
    u32 f_30;
    u32 f_34;
    u8 f_38;
    char pad_39[35];
    u8 f_5c;
};
int fn_00a5ec70(unk_00a5ec70_a0* a0, int a1) {
    if ((int)(a0) == (int)(0)) {
        return (int)(-21);
    }
    if ((u32)(a1) <= (u32)(91)) {
        return (int)(-21);
    }
    fn_00bc80a0((void*)(a0), (int)(0), (int)(92));
    fn_00a41a38((void*)(a0), (void*)((&a0->f_5c)), (void*)((char*)a0 + (int)(a1)), (int)(1));
    a0->f_38 = (u8)(1);
    a0->f_1c = (u32)(a0->f_0);
    a0->f_20 = (u32)(a0->f_4);
    a0->f_24 = (u32)(a0->f_8);
    a0->f_28 = (u32)(a0->f_c + 92);
    a0->f_2c = (u32)(a0->f_10);
    a0->f_30 = (u32)(a0->f_14);
    a0->f_34 = (u32)(a0->f_18);
    a0->f_c = (u32)(a0->f_c + 92);
    return (int)(0);
}

}
