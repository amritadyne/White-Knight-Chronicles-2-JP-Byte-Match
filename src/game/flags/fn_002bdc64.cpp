#include "wkc2.h"

extern "C" {


struct unk_002bdc64_a0 {
    char pad_0[11640];
    u16 f_2d78;
    char pad_2d7a[220554];
    u32 f_38b04;
    char pad_38b08[4];
    u8 f_38b0c;
};
int fn_002bdc64(unk_002bdc64_a0* a0) {
    if ((int)(a0->f_2d78) != (int)(65535)) {
        return (int)(1);
    }
    return (int)((int)((u32)(-__builtin_abs((int)((u32)((&a0->f_38b0c)) ^ (u32)(a0->f_38b04)))) >> 31));
}

}
