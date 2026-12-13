#include "wkc2.h"

extern "C" {


struct unk_007e5678_a0 {
    char pad_0[4860];
    u32 f_12fc;
    u16 f_1300;
};
void fn_007e5678(unk_007e5678_a0* a0, int a1, int a2, int a3) {
    FIELD(u16, (int)((int)((u32)(a0->f_1300) << 3) - (int)((u32)(a0->f_1300) << 1)) + (int)(a0->f_12fc), 0) = (u16)(-1);
    FIELD(u16, (int)((int)((u32)(a0->f_1300) << 3) - (int)((u32)(a0->f_1300) << 1)) + (int)(a0->f_12fc), 2) = (u16)(-1);
    FIELD(u16, (int)((int)((u32)(a0->f_1300) << 3) - (int)((u32)(a0->f_1300) << 1)) + (int)(a0->f_12fc), 4) = (u16)(0);
    FIELD(u16, (int)((int)((u32)(a0->f_1300) << 3) - (int)((u32)(a0->f_1300) << 1)) + (int)(a0->f_12fc), 0) = (u16)(a1);
    FIELD(u16, (int)((int)((u32)(a0->f_1300) << 3) - (int)((u32)(a0->f_1300) << 1)) + (int)(a0->f_12fc), 2) = (u16)(a2);
    FIELD(u16, (int)((int)((u32)(a0->f_1300) << 3) - (int)((u32)(a0->f_1300) << 1)) + (int)(a0->f_12fc), 4) = (u16)(a3);
    a0->f_1300 = (u16)(a0->f_1300 + 1);
}

}
