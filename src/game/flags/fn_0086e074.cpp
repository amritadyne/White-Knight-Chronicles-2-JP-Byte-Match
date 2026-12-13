#include "wkc2.h"

extern "C" {


struct unk_0086e074_a0 {
    char pad_0[200];
    u32 f_c8;
};
struct unk_0086e074_a1 {
    u8 f_0;
};
int fn_0086e074(unk_0086e074_a0* a0, unk_0086e074_a1* a1) {
    if ((int)(((u32)(a0->f_c8) >> 30) & 0x1) == (int)(0)) {
        if ((int)(((u32)(a0->f_c8) >> 29) & 0x1) == (int)(0)) {
            return (int)(1);
        }
    }
    a1->f_0 = (u8)(1);
    return (int)(1);
}

}
