// By hand: the pointer read once, built with -fno-strict-aliasing.
#include "wkc2.h"

extern "C" {


struct unk_00fe5890_a0 {
    float f_0;
    char pad_4[12];
    float f_10;
    char pad_14[12];
    float f_20;
    char pad_24[12];
    float f_30;
    char pad_34[12];
    float f_40;
    char pad_44[12];
    float f_50;
};
struct unk_00fe5890_a1 {
    char pad_0[16];
    float f_10;
    char pad_14[12];
    float f_20;
};
struct unk_00fe5890_a2 {
    char pad_0[28];
    float f_1c;
};
void fn_00fe5890(unk_00fe5890_a0* a0, unk_00fe5890_a1* a1, unk_00fe5890_a2* a2, void* a3) {
    void* v1;
    void* v2;
    void* v3;
    float* p = &a1->f_10;
    a2->f_1c = a0->f_0 * a1->f_20;
    v2 = (void*)(FIELD(u32, a3, 0));
    v1 = (void*)((char*)v2 + 32);
    v3 = (void*)((char*)v2 + 64);
    FIELD(u8, v2, 3) = (u8)(15);
    FIELD(float, v1, 0) = a0->f_20 * p[0];
    FIELD(float, v1, 4) = a0->f_30 * p[0];
    FIELD(float, v1, 8) = a0->f_10;
    FIELD(float, v1, 12) = a0->f_40;
    FIELD(float, v1, 16) = a0->f_50;
    FIELD(void*, a3, 0) = (void*)(v3);
}

}
