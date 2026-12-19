#include "wkc2.h"

extern "C" {


struct unk_0097fc2c_a0 {
    char pad_0[4];
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u8 f_14;
};
struct unk_0097fc2c_a1 {
    char pad_0[12];
    u32 f_c;
    u32 f_10;
    u8 f_14;
};
void fn_0097fc2c(unk_0097fc2c_a0* a0, unk_0097fc2c_a1* a1) {
    u32 v0;
    u32 v1;
    u8 v2;
    v0 = (u32)(a1->f_c);
    v1 = (u32)(a1->f_10);
    v2 = (u8)(a1->f_14);
    a0->f_8 = (u32)(0);
    a0->f_c = (u32)(v0);
    a0->f_10 = (u32)(v1);
    a0->f_14 = (u8)(v2);
    a0->f_4 = (u32)(0);
}

}
