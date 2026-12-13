#include "wkc2.h"

extern "C" {


struct unk_0003f970_a0 {
    char pad_0[8];
    u32 f_8;
    u32 f_c;
};
int fn_0003f970(unk_0003f970_a0* a0, int a1, void* a2, u32 a3) {
    int t0;
    int v1;
    int v3;
    if ((int)(a1) < (int)(a0->f_8)) {
        if ((int)(FIELD(u32, (int)((u32)(a1) << 2) + (int)(a0->f_c), 0)) != (int)(0)) {
            t0 = ((int (*)(void*, int))(FIELD(u32, (int)((u32)(a1) << 2) + (int)(a0->f_c), 0)))((void*)(a2), (int)((int)a3));
            v1 = (int)(t0);
        } else {
            v1 = (int)(0);
        }
        v3 = (int)(v1);
    } else {
        v3 = (int)(0);
    }
    return (int)(v3);
}

}
