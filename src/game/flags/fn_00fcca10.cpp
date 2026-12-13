#include "wkc2.h"

extern "C" {


struct unk_00fcca10_a0_0;
struct unk_00fcca10_a0_0 {
    u32 f_0;
};
struct unk_00fcca10_a0 {
    unk_00fcca10_a0_0* f_0;
    void* f_4;
};
void fn_00fcca10(unk_00fcca10_a0* a0, int a1, void* a2) {
    int v0;
    a0->f_0 = (unk_00fcca10_a0_0*)(a1);
    a0->f_4 = (void*)(a2);
    if ((int)(a2) <= (int)(0)) {
        return;
    }
    for (v0 = 0; v0 < (int)(a2); v0++) {
        FIELD(u32, (int)((u32)((int)(v0) * 1) << 2) + (int)(a0->f_0->f_0), 0) = (u32)(-1);
    }
}

}
