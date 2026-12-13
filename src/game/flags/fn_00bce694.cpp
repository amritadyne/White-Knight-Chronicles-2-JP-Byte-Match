#include "wkc2.h"

extern "C" {

void fn_00bce5b4(void*, void*);

struct unk_00bce694_a0 {
    char pad_0[4];
    u32 f_4;
    char pad_8[8];
    u32 f_10;
};
int fn_00bce694(unk_00bce694_a0* a0, void* a1, int a2) {
    int v0;
    if ((u32)((char*)a1 + (int)(a2)) > (u32)(a0->f_4)) {
        v0 = (int)((int)(a0->f_4) - (int)(a1));
    } else {
        v0 = (int)(a2);
    }
    fn_00bce5b4((void*)(a0), (void*)(a1));
    a0->f_10 = (u32)((int)(a0->f_10) + (int)((u32)(v0) << 3));
    a0->f_4 = (u32)((int)(a0->f_4) - (int)(v0));
    return (int)(v0);
}

}
