#include "wkc2.h"

extern "C" {


struct unk_00423560_a0 {
    char pad_0[4];
    u32 f_4;
    u16 f_8;
};
void* fn_00423560(unk_00423560_a0* a0, int a1) {
    int v0;
    u32 v2;
    v2 = (u32)(a0->f_4);
    for (v0 = 0; (u32)v0 < a0->f_8; v0++) {
        if ((int)(FIELD(u32, v2, 0)) != (int)(0)) {
            if ((int)(FIELD(u32, v2, 16)) == (int)(a1)) {
                return (void*)(v2);
            }
        }
        v2 = (u32)((char*)v2 + 20);
    }
    return (void*)(0);
}


}
