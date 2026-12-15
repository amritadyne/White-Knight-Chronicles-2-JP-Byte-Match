#include "wkc2.h"

extern "C" {


struct unk_003f6f48_a0 {
    char pad_0[8];
    u32 f_8;
};
void fn_003f6f48(unk_003f6f48_a0* a0) {
    int v0;
    int v2;
    if ((int)(a0->f_8) == (int)(0)) {
        return;
    }
    v2 = (int)(a0->f_8 + 208);
    for (v0 = 0; v0 < 16; v0++) {
        if ((int)(FIELD(u32, v2, 0)) < (int)(0)) {
            FIELD(u32, v2, 0) = (u32)((u32)(FIELD(u32, v2, 0)) | 0x80000);
        }
        v2 = (int)((char*)v2 + 120);
    }
}

}
