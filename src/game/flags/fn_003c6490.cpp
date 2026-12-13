#include "wkc2.h"

extern "C" {

int fn_00032510(int, void*);

struct unk_003c6490_a0_4;
struct unk_003c6490_a0_8;
struct unk_003c6490_a0_4 {
    u8 f_0;
};
struct unk_003c6490_a0_8 {
    u8 f_0;
};
struct unk_003c6490_a0 {
    char pad_0[4];
    unk_003c6490_a0_4* f_4;
    unk_003c6490_a0_8* f_8;
};
struct unk_003c6490_a1 {
    char pad_0[4];
    u32 f_4;
};
int fn_003c6490(unk_003c6490_a0* a0, unk_003c6490_a1* a1) {
    int t0;
    int t1;
    if ((int)(a1->f_4) != (int)(0)) {
        t0 = fn_00032510((int)(1), (void*)(a1->f_4));
        a0->f_4 = (unk_003c6490_a0_4*)(t0);
        if ((int)(a1->f_4) != (int)(0)) {
            t1 = fn_00032510((int)(1), (void*)(a1->f_4));
            a0->f_8 = (unk_003c6490_a0_8*)(t1);
        }
    }
    a0->f_4->f_0 = (u8)(0);
    a0->f_8->f_0 = (u8)(0);
    return (int)(1);
}

}
