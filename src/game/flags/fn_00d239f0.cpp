#include "wkc2.h"

extern "C" {


struct unk_00d239f0_a0 {
    u32 f_0;
    u32 f_4;
};
void fn_00d239f0(unk_00d239f0_a0* a0, float f0) {
    u32 v0;
    int v2;
    if ((int)(a0->f_4) <= (int)(0)) {
        return;
    }
    v0 = (u32)(a0->f_4);
    v2 = (int)(0);
    do {
        FIELD(float, ((int)((u32)(v2) << 4) + (int)(a0->f_0)) + 12, 0) = FIELD(float, ((int)((u32)(v2) << 4) + (int)(a0->f_0)) + 12, 0) - f0;
        v0 = (u32)(a0->f_4);
        v2 = (int)(v2 + 1);
    } while ((int)(v0) > (int)(v2));
}

}
