#include "wkc2.h"

extern "C" {


struct unk_00498880_a0 {
    char pad_0[20];
    u32 f_14;
};
u32 fn_00498880(unk_00498880_a0* a0, int a1) {
    return (u32)(FIELD(u32, (int)((int)((u32)(a1) << 4) - (int)((u32)(a1) << 2)) + (int)(a0->f_14), 4));
}

}
