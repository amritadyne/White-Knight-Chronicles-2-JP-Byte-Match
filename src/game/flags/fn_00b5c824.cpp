#include "wkc2.h"

extern "C" {


struct unk_00b5c824_a0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[34];
    u16 f_36;
    char pad_38[4];
    u32 f_3c;
};
struct unk_00b5c824_a1 {
    u16 f_0;
};
void* fn_00b5c824(unk_00b5c824_a0* a0, unk_00b5c824_a1* a1) {
    int v1;
    if ((u32)(a0->f_36) > (u32)(a1->f_0)) {
        v1 = (int)((char*)((char*)a0 + (int)(FIELD(u32, (char*)((char*)((char*)a0 + (int)((u32)(a1->f_0) << 3)) + (int)(a0->f_3c)) + (int)(a0->f_10), 0))) + (int)(a0->f_10));
    } else {
        v1 = (int)(0);
    }
    return (void*)(v1);
}

}
