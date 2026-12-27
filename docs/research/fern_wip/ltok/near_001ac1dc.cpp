// flags -O2
#include "wkc2.h"

extern "C" {

void fn_00bc5a70(void*, void*, u32);
int fn_00bded8c(void*);

struct unk_001ac1dc_a0 {
    char pad_0[8];
    u8 f_8;
    char pad_9[219];
    u32 f_e4;
};
void fn_001ac1dc(unk_001ac1dc_a0* a0) {
    void* t0;
    int v0;
    t0 = (void*)fn_00bded8c((void*)((&a0->f_8)));
    if ((int)(a0->f_e4) != (int)(0)) {
        v0 = (int)((int)(FIELD(u32, FIELD(u32, a0->f_e4 + 4, 4), 0)) + (int)(FIELD(u32, a0->f_e4 + 4, 0)));
    } else {
        v0 = (int)(0);
    }
    fn_00bc5a70((void*)(v0), (void*)((char*)t0 + (int)(FIELD(u16, t0, 16))), (u32)((u32)((u32)(FIELD(u32, t0, 12)) >> 18) & 0x3fff));
}

}
