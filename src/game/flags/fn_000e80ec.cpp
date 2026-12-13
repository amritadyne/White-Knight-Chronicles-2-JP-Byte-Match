#include "wkc2.h"

extern "C" {

int fn_000e95a0(void*);
void fn_000ea240(u32, u32, int);
int fn_01059728(u32);

struct unk_000e80ec_a0 {
    char pad_0[40];
    u32 f_28;
    u32 f_2c;
    u32 f_30;
    u32 f_34;
    u32 f_38;
};
int fn_000e80ec(unk_000e80ec_a0* a0) {
    int t0;
    int t3;
    int v0;
    t0 = fn_01059728((u32)(a0->f_28));
    if ((int)(t0) >= (int)(0)) {
        fn_000ea240((u32)(a0->f_38), (u32)((u32)((int)((u32)(a0->f_34) << 2) + (int)((u32)(a0->f_34) << 5)) & 0xfffffffc), (int)(2));
        fn_000ea240((u32)(a0->f_2c), (u32)(a0->f_30), (int)(2));
        t3 = fn_000e95a0((void*)(a0));
        v0 = (int)((u32)(t3) & (u32)((int)((u32)(t3) | (u32)(t3 + -1)) >> 31));
    } else {
        v0 = (int)(t0);
    }
    return (int)(v0);
}

}
