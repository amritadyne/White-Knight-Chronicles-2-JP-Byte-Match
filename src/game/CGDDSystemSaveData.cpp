#include "wkc2.h"

extern "C" {


struct unk_0041d6bc_a0_4;
struct unk_0041d6bc_a0_4 {
    u64 f_0;
};
struct unk_0041d6bc_a0 {
    char pad_0[4];
    unk_0041d6bc_a0_4* f_4;
};
int fn_0041d6bc(unk_0041d6bc_a0* a0) {
    int v1;
    if ((int)(a0->f_4) != (int)(0)) {
        v1 = (int)(((u64)(int)(a0->f_4->f_0) >> 63));
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}



struct unk_0041d4e8_a0_4;
struct unk_0041d4e8_a0_4 {
    u64 f_0;
};
struct unk_0041d4e8_a0 {
    char pad_0[4];
    unk_0041d4e8_a0_4* f_4;
};
int fn_0041d4e8(unk_0041d4e8_a0* a0) {
    int v1;
    if ((int)(a0->f_4) != (int)(0)) {
        v1 = (int)(a0->f_4->f_0 >> 63);
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}

}
