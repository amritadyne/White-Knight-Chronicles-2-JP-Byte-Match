#include "wkc2.h"

extern "C" {


struct unk_005f5338_a0_1054;
struct unk_005f5338_a0_1054 {
    char pad_0[440];
    u32 f_1b8;
};
struct unk_005f5338_a0 {
    char pad_0[4180];
    unk_005f5338_a0_1054* f_1054;
};
int fn_005f5338(unk_005f5338_a0* a0) {
    if ((int)(a0->f_1054) != (int)(0)) {
        if ((int)(((u32)(a0->f_1054->f_1b8) >> 27) & 0x1) != (int)(0)) {
            return (int)(1);
        }
        return (int)((int)(((u32)(a0->f_1054->f_1b8) >> 26) & 0x1));
    }
    return (int)(0);
}

}
