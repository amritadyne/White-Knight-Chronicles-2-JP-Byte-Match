#include "wkc2.h"

extern "C" {


struct unk_0056f1c8_a0 {
    void* f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
    u32 f_20;
};
struct unk_0056f1c8_a1 {
    char pad_0[24];
    u32 f_18;
};
void fn_0056f1c8(unk_0056f1c8_a0* a0, unk_0056f1c8_a1* a1) {
    a0->f_0 = (void*)(a1);
    a0->f_4 = (u32)(0);
    a0->f_20 = (u32)(0);
    a0->f_8 = (u32)(0);
    a0->f_c = (u32)(0);
    a0->f_10 = (u32)(0);
    a0->f_14 = (u32)(0);
    a0->f_18 = (u32)(0);
    a0->f_1c = (u32)(0);
    a0->f_4 = (u32)(a1->f_18);
}

}
