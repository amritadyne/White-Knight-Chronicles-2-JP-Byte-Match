#include "wkc2.h"

extern "C" {


struct unk_0060fc78_a0 {
    char pad_0[1156];
    u32 f_484;
};
struct unk_0060fc78_a1 {
    u8 f_0;
};
int fn_0060fc78(unk_0060fc78_a0* a0, unk_0060fc78_a1* a1) {
    if ((int)(a0->f_484) >= (int)(0)) {
        if ((int)(((u32)(a0->f_484) >> 27) & 0x1) != (int)(0)) {
        } else {
            return (int)(1);
        }
    }
    a1->f_0 = (u8)(1);
    return (int)(1);
}

}
