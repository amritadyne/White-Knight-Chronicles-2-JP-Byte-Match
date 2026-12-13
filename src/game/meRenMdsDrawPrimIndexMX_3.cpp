#include "wkc2.h"

extern "C" {


struct unk_00c7a760_a0 {
    char pad_0[12];
    u32 f_c;
    u32 f_10;
};
int fn_00c7a760(unk_00c7a760_a0* a0) {
    int v1;
    if ((int)(a0->f_c) != (int)(0)) {
        v1 = (int)(((u64)(-__builtin_abs((int)(a0->f_10))) >> 63));
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}

}
