#include "wkc2.h"

extern "C" {


struct unk_009b04d4_a0 {
    char pad_0[20];
    float f_14;
    float f_18;
    float f_1c;
};
struct unk_009b04d4_a1 {
    float f_0;
    float f_4;
    float f_8;
};
void fn_009b04d4(unk_009b04d4_a0* a0, unk_009b04d4_a1* a1) {
    a0->f_14 = a1->f_0;
    a0->f_18 = a1->f_4;
    a0->f_1c = a1->f_8;
}

}
