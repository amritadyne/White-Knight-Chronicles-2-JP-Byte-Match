#include "wkc2.h"



extern "C" {

int fn_00053060(void*, void*, u32);

struct unk_00714dc0_a0 {
    char pad_0[59608];
    u32 f_7c;
    u32 f_80;
    u32 f_x; bool f_84;
};
struct unk_00714dc0_a1 {
    char pad_0[404];
    u32 f_194;
};
void fn_00714dc0(unk_00714dc0_a0* a0, unk_00714dc0_a1* a1) {
    int t0;
    u32 v0;
    int v1;
    v0 = (u32)(a1->f_194);
    if ((int)(a0->f_84) == (int)(0)) {
        return;
    }
    t0 = fn_00053060((void*)(a1), (void*)(v0), (u32)(a0->f_7c));
    for (v1 = 0; v1 < 4; v1++) {
        fn_00053060((void*)(a1), (void*)(v0), (u32)((char*)a0->f_80 + (int)(v1) * 1));
    }
    a0->f_84 = (u8)(0);
}

}


