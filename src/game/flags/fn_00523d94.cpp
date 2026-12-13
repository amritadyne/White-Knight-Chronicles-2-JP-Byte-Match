#include "wkc2.h"

extern "C" {

float fn_00041b94(int);

struct unk_00523d94_a2_0;
struct unk_00523d94_a2_0 {
    char pad_0[6164];
    float f_1814;
};
struct unk_00523d94_a2 {
    unk_00523d94_a2_0* f_0;
};
int fn_00523d94(int a0, int a1, unk_00523d94_a2* a2) {
    float t0;
    unk_00523d94_a2_0* v0;
    v0 = (unk_00523d94_a2_0*)(a2->f_0);
    t0 = fn_00041b94((int)(a0));
    v0->f_1814 = t0;
    return (int)(0);
}

}
