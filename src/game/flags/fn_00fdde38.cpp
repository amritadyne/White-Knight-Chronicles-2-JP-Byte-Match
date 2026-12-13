#include "wkc2.h"

extern "C" {


struct unk_00fdde38_a0_8;
struct unk_00fdde38_a0_8 {
    char pad_0[16];
    float f_10;
    char pad_14[76];
    float f_60;
    char pad_64[76];
    float f_b0;
    char pad_b4[76];
    float f_100;
};
struct unk_00fdde38_a0 {
    char pad_0[8];
    unk_00fdde38_a0_8* f_8;
};
struct unk_00fdde38_a1 {
    float f_0;
    float f_4;
    float f_8;
    float f_c;
};
void fn_00fdde38(unk_00fdde38_a0* a0, unk_00fdde38_a1* a1) {
    a1->f_0 = a0->f_8->f_10;
    a1->f_4 = a0->f_8->f_60;
    a1->f_8 = a0->f_8->f_b0;
    a1->f_c = a0->f_8->f_100;
}

}
