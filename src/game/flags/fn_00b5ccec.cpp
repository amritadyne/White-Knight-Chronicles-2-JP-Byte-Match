#include "wkc2.h"

extern "C" {


struct unk_00b5ccec_a0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[36];
    u16 f_38;
    char pad_3a[6];
    u32 f_40;
};
struct unk_00b5ccec_a1 {
    char pad_0[2];
    u16 f_2;
};
void* fn_00b5ccec(unk_00b5ccec_a0* a0, unk_00b5ccec_a1* a1) {
    int v1;
    if ((u32)(a0->f_38) > (u32)(a1->f_2)) {
        v1 = (int)((char*)((char*)a0 + (int)(FIELD(u32, (char*)((char*)((char*)a0 + (int)((u32)(a1->f_2) << 3)) + (int)(a0->f_40)) + (int)(a0->f_10), 0))) + (int)(a0->f_10));
    } else {
        v1 = (int)(0);
    }
    return (void*)(v1);
}

}
