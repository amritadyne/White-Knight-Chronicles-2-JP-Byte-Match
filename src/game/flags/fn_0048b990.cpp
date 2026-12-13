#include "wkc2.h"

extern "C" {


struct unk_0048b990_a0 {
    char pad_0[12];
    u32 f_c;
    char pad_10[12];
    u32 f_1c;
    char pad_20[12];
    u32 f_2c;
    char pad_30[12];
    u32 f_3c;
    char pad_40[4];
    u32 f_44;
};
void fn_0048b990(unk_0048b990_a0* a0) {
    if ((int)(a0->f_44) != (int)(2)) {
        if ((u32)(a0->f_44) > (u32)(2)) {
            if ((int)(a0->f_44) != (int)(3)) {
                if ((int)(a0->f_44) != (int)(4)) {
                    return;
                }
                a0->f_3c = (u32)(a0->f_3c + 1);
                return;
            }
            a0->f_2c = (u32)(a0->f_2c + 1);
            return;
        }
        if ((int)(a0->f_44) != (int)(1)) {
            return;
        }
        a0->f_c = (u32)(a0->f_c + 1);
        return;
    }
    a0->f_1c = (u32)(a0->f_1c + 1);
}

}
