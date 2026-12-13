#include "wkc2.h"

extern "C" {


struct unk_00b78d00_l;
struct unk_00b78d00_a0_5c;
struct unk_00b78d00_l {
    char pad_0[4];
    u32 f_4;
};
struct unk_00b78d00_a0_5c {
    char pad_0[24];
    u16 f_18;
    u16 f_1a;
    u16 f_1c;
    u16 f_1e;
    float f_20;
    float f_24;
    float f_28;
    float f_2c;
    float f_30;
    float f_34;
    float f_38;
    float f_3c;
    float f_40;
    float f_44;
};
struct unk_00b78d00_a0 {
    char pad_0[92];
    unk_00b78d00_a0_5c* f_5c;
};
struct unk_00b78d00_a1 {
    u16 f_0;
};
struct unk_00b78d00_a2 {
    u16 f_0;
};
struct unk_00b78d00_a3 {
    u16 f_0;
};
struct unk_00b78d00_a4 {
    u16 f_0;
};
struct unk_00b78d00_a5 {
    float f_0;
};
struct unk_00b78d00_a6 {
    float f_0;
};
struct unk_00b78d00_a7 {
    float f_0;
    float f_4;
    float f_8;
    float f_c;
};
void fn_00b78d00(unk_00b78d00_a0* a0, unk_00b78d00_a1* a1, unk_00b78d00_a2* a2, unk_00b78d00_a3* a3, unk_00b78d00_a4* a4, unk_00b78d00_a5* a5, unk_00b78d00_a6* a6, unk_00b78d00_a7* a7, float* a8) {
    a5->f_0 = a0->f_5c->f_20;
    a6->f_0 = a0->f_5c->f_24;
    a7->f_0 = a0->f_5c->f_28;
    a7->f_4 = a0->f_5c->f_2c;
    a7->f_8 = a0->f_5c->f_30;
    a7->f_c = a0->f_5c->f_34;
    a1->f_0 = (u16)(a0->f_5c->f_18);
    a8[0] = a0->f_5c->f_38;
    a2->f_0 = (u16)(a0->f_5c->f_1a);
    a8[1] = a0->f_5c->f_3c;
    a3->f_0 = (u16)(a0->f_5c->f_1c);
    a8[2] = a0->f_5c->f_40;
    a4->f_0 = (u16)(a0->f_5c->f_1e);
    a8[3] = a0->f_5c->f_44;

}

}
