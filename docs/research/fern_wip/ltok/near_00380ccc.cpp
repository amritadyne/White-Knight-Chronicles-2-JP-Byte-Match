// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00035700(u32);

struct unk_00380ccc_a0 {
    char pad_0[24];
    u32 f_18;
    char pad_1c[5];
    u8 f_21;
    u8 f_22;
};
int fn_00380ccc(unk_00380ccc_a0* a0) {
    int t0;
    int t1;
    int t2;
    if ((int)(a0->f_22) != (int)(0)) {
        if ((int)(a0->f_21) != (int)(0)) {
            return (int)(1);
        }
        t0 = (int)fn_00035700((u32)(a0->f_18));
        if ((int)(t0) != (int)(0)) {
            if ((int)(a0->f_18) != (int)(-1)) {
                t1 = (int)fn_00035700((u32)(a0->f_18));
                if ((int)(t1) == (int)(6)) {
                    a0->f_21 = (u8)(1);
                    return (int)(1);
                }
                t2 = (int)fn_00035700((u32)(a0->f_18));
                if ((int)(t2) < (int)(0)) {
                    a0->f_21 = (u8)(1);
                    return (int)(1);
                }
                return (int)(1);
            }
        }
    }
    return (int)(0);
}

}
