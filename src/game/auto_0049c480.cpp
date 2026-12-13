#include "wkc2.h"

extern "C" {


struct unk_0049d298_a0 {
    char pad_0[8];
    float f_8;
    float f_c;
    float f_10;
    char pad_14[4];
    float f_18;
    float f_1c;
};
int fn_0049d298(unk_0049d298_a0* a0, float f0, float f1, float f2) {
    if (a0->f_c + a0->f_1c * -0.5f > f1) return 0;
    if (a0->f_c + a0->f_1c * 0.5f < f1) return 0;
    float dx = f0 - a0->f_8;
    float dz = f2 - a0->f_10;
    if (dx * dx + dz * dz < a0->f_18) return 1;
    return 0;
}
}
