#include "wkc2.h"

extern "C" {


struct unk_00639e70_a0 {
    char pad_0[352];
    u32 f_160;
};
struct unk_00639e70_a1 {
    u8 f_0;
};
int fn_00639e70(unk_00639e70_a0* a0, unk_00639e70_a1* a1) {
    if ((int)(((u32)(a0->f_160) >> 29) & 0x1) == (int)(0)) {
        if ((int)(((u32)(a0->f_160) >> 30) & 0x1) == (int)(0)) {
            return (int)(1);
        }
    }
    a1->f_0 = (u8)(1);
    return (int)(1);
}

}
