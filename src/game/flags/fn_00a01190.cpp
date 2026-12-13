#include "wkc2.h"

extern "C" {

int fn_009c1e7c(u32);

struct unk_00a01190_a0 {
    u32 f_0;
    u8 f_4;
};
u8 fn_00a01190(unk_00a01190_a0* a0) {
    int t0;
    u8 v1;
    if ((int)(a0->f_4) == (int)(0)) {
        a0->f_4 = (u8)(1);
        t0 = fn_009c1e7c((u32)(a0->f_0));
        v1 = (u8)(a0->f_4);
    } else {
        v1 = (u8)(a0->f_4);
    }
    return (u8)((u8)v1);
}

}
