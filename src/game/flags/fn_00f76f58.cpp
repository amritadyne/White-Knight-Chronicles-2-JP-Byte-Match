#include "wkc2.h"

extern "C" {

void fn_01057484(u32, u32, int);

struct unk_00f76f58_a0_0;
struct unk_00f76f58_a0_0 {
    char pad_0[16];
    u32 f_10;
};
struct unk_00f76f58_a0 {
    unk_00f76f58_a0_0* f_0;
    char pad_4[12];
    u32 f_10;
    char pad_14[8];
    u32 f_1c;
    char pad_20[8];
    u8 f_28;
    u8 f_29;
};
struct unk_00f76f58_a1 {
    u32 f_0;
};
void fn_00f76f58(unk_00f76f58_a0* a0, unk_00f76f58_a1* a1) {
    u32 v0;
    int v1;
    v0 = (u32)(a0->f_0->f_10);
    fn_01057484((u32)(a0->f_10), (u32)(a1->f_0), (int)((int)((u32)(a0->f_0->f_10) << 6) - (int)((u32)(a0->f_0->f_10) << 4)));
    for (v1 = 0; v1 < (int)(v0); v1++) {
        FIELD(u32, (int)((u32)((int)(v1) * 1) << 2) + (int)(a0->f_1c), 0) = (u32)(1);
    }
    a0->f_29 = (u8)(0);
    a0->f_28 = (u8)(1);
}

}
