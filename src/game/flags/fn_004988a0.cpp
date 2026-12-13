#include "wkc2.h"

extern "C" {


struct unk_004988a0_a0 {
    char pad_0[20];
    u32 f_14;
};
u32 fn_004988a0(unk_004988a0_a0* a0, int a1) {
    return (u32)(FIELD(u32, (int)((int)((u32)(a1) << 4) - (int)((u32)(a1) << 2)) + (int)(a0->f_14), 8));
}

}
