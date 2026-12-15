#include "wkc2.h"

extern "C" {


struct unk_004ab154_a0 {
    u32 f_0;
    char pad_4[16];
    u32 f_14;
    char pad_18[12];
    u32 f_24;
    char pad_28[12];
    u32 f_34;
    char pad_38[12];
    u32 f_44;
};
void fn_004ab154(unk_004ab154_a0* a0) {
    if ((int)(a0->f_0) != (int)(2)) {
        if ((u32)(a0->f_0) > (u32)(2)) {
            if ((int)(a0->f_0) != (int)(3)) {
                if ((int)(a0->f_0) != (int)(4)) {
                    return;
                }
                a0->f_44 = (u32)(a0->f_44 + 1);
                return;
            }
            a0->f_24 = (u32)(a0->f_24 + 1);
            return;
        }
        if ((int)(a0->f_0) != (int)(1)) {
            return;
        }
        a0->f_14 = (u32)(a0->f_14 + 1);
        return;
    }
    a0->f_34 = (u32)(a0->f_34 + 1);
}

}
