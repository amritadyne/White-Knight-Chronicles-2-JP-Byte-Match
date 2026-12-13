#include "wkc2.h"

extern "C" {


struct unk_00498e0c_a0 {
    char pad_0[44];
    u32 f_2c;
};
u32 fn_00498e0c(unk_00498e0c_a0* a0, int a1) {
    return (u32)(FIELD(u32, (int)((int)((u32)(a1) << 4) - (int)((u32)(a1) << 2)) + (int)(a0->f_2c), 8));
}

}
