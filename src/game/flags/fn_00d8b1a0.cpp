#include "wkc2.h"

extern "C" {

void fn_01056b64(int, int, int, int, void*);

struct unk_00d8b1a0_l;
struct unk_00d8b1a0_l {
    float f_0;
    char pad_4[12];
    float f_10;
    char pad_14[12];
    float f_20;
    char pad_24[12];
    vec f_30;
    vec f_40;
};
struct unk_00d8b1a0_a4 {
    float f_0;
};
struct unk_00d8b1a0_a5 {
    float f_0;
};
struct unk_00d8b1a0_a6 {
    float f_0;
};
struct unk_00d8b1a0_a7 {
    vec f_0;
};
struct unk_00d8b1a0_a8 {
    vec f_0;
};
void fn_00d8b1a0(int a0, int a1, int a2, int a3, unk_00d8b1a0_a4* a4, unk_00d8b1a0_a5* a5, unk_00d8b1a0_a6* a6, unk_00d8b1a0_a7* a7, unk_00d8b1a0_a8* a8) {
    unk_00d8b1a0_l l;
    fn_01056b64((int)(a0), (int)(a1), (int)(a2), (int)(a3), (void*)((&l)));
    a7->f_0 = l.f_30;
    a8->f_0 = l.f_40;
    a5->f_0 = l.f_10;
    a6->f_0 = l.f_20;
    a4->f_0 = l.f_0;
}

}
