#include "wkc2.h"

extern "C" {


struct unk_0002d14c_a0 {
    char pad_0[16];
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
    u32 f_20;
    u32 f_24;
    u32 f_28;
};
void fn_0002d14c(unk_0002d14c_a0* a0, int a1, int a2, int a3) {
    a0->f_18 = (u32)(a2);
    a0->f_24 = (u32)(0);
    a0->f_20 = (u32)(a1);
    a0->f_28 = (u32)(a3);
    a0->f_10 = (u32)(a2);
    a0->f_14 = (u32)(0);
    a0->f_1c = (u32)(0);
}

}
