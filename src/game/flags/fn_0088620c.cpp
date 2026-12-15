#include "wkc2.h"

extern "C" {


struct unk_0088620c_a0 {
    char pad_0[48];
    u32 f_30;
};
struct unk_0088620c_a1 {
    u8 f_0;
};
int fn_0088620c(unk_0088620c_a0* a0, unk_0088620c_a1* a1) {
    if ((int)(((u32)(a0->f_30) >> 27) & 0x1) == (int)(0)) {
        if ((int)(((u32)(a0->f_30) >> 26) & 0x1) == (int)(0)) {
            return (int)(1);
        }
    }
    a1->f_0 = (u8)(1);
    return (int)(1);
}

}
