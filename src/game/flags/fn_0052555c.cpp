#include "wkc2.h"

extern "C" {


struct unk_0052555c_a0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    char pad_c[12];
    u32 f_18;
    u32 f_1c;
    u32 f_20;
    float f_24;
};
struct unk_0052555c_a1 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    float f_18;
};
void fn_0052555c(unk_0052555c_a0* a0, unk_0052555c_a1* a1) {
    a1->f_0 = (u32)(a0->f_0);
    a1->f_4 = (u32)(a0->f_4);
    a1->f_8 = (u32)(a0->f_8);
    a1->f_18 = a0->f_24;
    a1->f_c = (u32)(a0->f_18);
    a1->f_10 = (u32)(a0->f_1c);
    a1->f_14 = (u32)(a0->f_20);
}

}
