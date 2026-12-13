#include "wkc2.h"

extern "C" {


struct unk_00fe2b6c_a0_c;
struct unk_00fe2b6c_a0_c_c4;
struct unk_00fe2b6c_a0_c {
    char pad_0[196];
    unk_00fe2b6c_a0_c_c4* f_c4;
};
struct unk_00fe2b6c_a0_c_c4 {
    char pad_0[16];
    float f_10;
    char pad_14[76];
    float f_60;
    char pad_64[76];
    float f_b0;
    char pad_b4[76];
    float f_100;
};
struct unk_00fe2b6c_a0 {
    char pad_0[12];
    unk_00fe2b6c_a0_c* f_c;
};
struct unk_00fe2b6c_a1 {
    float f_0;
    float f_4;
    float f_8;
    float f_c;
};
void fn_00fe2b6c(unk_00fe2b6c_a0* a0, unk_00fe2b6c_a1* a1) {
    if ((int)(a0->f_c) == (int)(0)) {
        return;
    }
    a1->f_0 = a0->f_c->f_c4->f_10;
    a1->f_4 = a0->f_c->f_c4->f_60;
    a1->f_8 = a0->f_c->f_c4->f_b0;
    a1->f_c = a0->f_c->f_c4->f_100;
}

}
