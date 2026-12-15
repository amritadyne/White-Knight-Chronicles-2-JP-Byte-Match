#include "wkc2.h"

extern "C" {


struct unk_00c92a08_a0 {
    char pad_0[4];
    u32 f_4;
    char pad_8[12];
    u32 f_14;
};
int fn_00c92a08(unk_00c92a08_a0* a0) {
    u32 v0;
    u32 v2;
    u32 v4;
    u32 v5;
    v0 = (u32)(a0->f_14);
    if ((int)(a0->f_4) != (int)(0)) {
        v2 = (u32)(v0);
        v4 = (u32)(a0->f_4);
        do {
            v2 = (u32)((int)(v2) + (int)(FIELD(u32, v4, 20)));
            v4 = (u32)(FIELD(u32, v4, 4));
        } while ((int)(v4) != (int)(0));
        v5 = (u32)(v2);
    } else {
        v5 = (u32)(v0);
    }
    return (int)((int)v5);
}

}
