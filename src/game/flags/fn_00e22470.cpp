#include "wkc2.h"

extern "C" {


struct unk_00e22470_a1_8;
struct unk_00e22470_a1_8 {
    char pad_0[20];
    float f_14;
    float f_18;
};
struct unk_00e22470_a0 {
    char pad_0[8];
    float f_8;
};
struct unk_00e22470_a1 {
    char pad_0[8];
    unk_00e22470_a1_8* f_8;
};
void fn_00e22470(unk_00e22470_a0* a0, unk_00e22470_a1* a1) {
    a1->f_8->f_14 = a0->f_8;
    a1->f_8->f_18 = a0->f_8;
}

}
