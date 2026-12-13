#include "wkc2.h"

extern "C" {


struct unk_00f982f0_a0 {
    char pad_0[108];
    u32 f_6c;
    char pad_70[8];
    u32 f_78;
};
void fn_00f982f0(unk_00f982f0_a0* a0, int a1, int a2) {
    if ((int)((int)(signed char)(a2)) != (int)(0)) {
        FIELD(u32, (int)((u32)(a1) << 2) + (int)(a0->f_78), 0) = (u32)(0);
        return;
    }
    FIELD(float, (int)((u32)(a1) << 2) + (int)(a0->f_6c), 0) = 1.0f;
}

}
