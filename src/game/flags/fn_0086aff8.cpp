#include "wkc2.h"

extern "C" {


struct unk_0086aff8_a0 {
    char pad_0[1472];
    u32 f_5c0;
};
struct unk_0086aff8_a1 {
    u8 f_0;
};
int fn_0086aff8(unk_0086aff8_a0* a0, unk_0086aff8_a1* a1) {
    if ((int)(((u32)(a0->f_5c0) >> 28) & 0x1) == (int)(0)) {
        if ((int)(((u32)(a0->f_5c0) >> 26) & 0x1) == (int)(0)) {
            return (int)(1);
        }
    }
    a1->f_0 = (u8)(1);
    return (int)(1);
}

}
