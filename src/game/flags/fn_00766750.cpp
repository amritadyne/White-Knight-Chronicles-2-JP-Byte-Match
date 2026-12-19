#include "wkc2.h"

extern "C" {


struct unk_00766750_a0 {
    char pad_0[996];
    u32 f_3e4;
};
u16 fn_00766750(unk_00766750_a0* a0, int a1) {
    int v0;
    int v1;
    int v2;
    int v3;
    int v4;
    if ((int)(a0->f_3e4) != (int)(0)) {
        if ((int)(a0->f_3e4) != (int)(1)) {
            if ((int)(a0->f_3e4) != (int)(2)) {
                if ((int)(a0->f_3e4) != (int)(4)) {
                    if ((int)(a0->f_3e4) == (int)(3)) {
                        v0 = (int)(a1 + 64);
                    } else {
                        v0 = (int)(a1);
                    }
                    v1 = (int)(v0);
                } else {
                    v1 = (int)(a1 + 160);
                }
                v2 = (int)(v1);
            } else {
                v2 = (int)(a1 + 160);
            }
            v3 = (int)(v2);
        } else {
            v3 = (int)(a1 + 160);
        }
        v4 = (int)(v3);
    } else {
        v4 = (int)(a1 + 128);
    }
    return (u16)((u16)v4);
}

}
