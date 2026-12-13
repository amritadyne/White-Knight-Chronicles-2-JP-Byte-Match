#include "wkc2.h"

extern "C" {


struct unk_009b04f0_a0 {
    char pad_0[8];
    float f_8;
    float f_c;
    float f_10;
};
struct unk_009b04f0_a1 {
    float f_0;
    float f_4;
    float f_8;
};
void fn_009b04f0(unk_009b04f0_a0* a0, unk_009b04f0_a1* a1) {
    a0->f_8 = a1->f_0;
    a0->f_c = a1->f_4;
    a0->f_10 = a1->f_8;
}

}
