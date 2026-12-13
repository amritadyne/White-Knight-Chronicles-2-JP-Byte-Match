#include "wkc2.h"

extern "C" {

int fn_009c1f80(u32, void*);

struct unk_00a011e0_a0 {
    u32 f_0;
    u8 f_4;
};
u8 fn_00a011e0(unk_00a011e0_a0* a0, void* a1) {
    int t0;
    u8 v1;
    if ((int)(a0->f_4) == (int)(0)) {
        a0->f_4 = (u8)(1);
        t0 = fn_009c1f80((u32)(a0->f_0), (void*)(a1));
        v1 = (u8)(a0->f_4);
    } else {
        v1 = (u8)(a0->f_4);
    }
    return (u8)((u8)v1);
}

}
