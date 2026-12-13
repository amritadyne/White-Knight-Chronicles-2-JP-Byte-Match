#include "wkc2.h"

extern "C" {


struct unk_00b308e0_a0_c;
struct unk_00b308e0_a0_c {
    u32 f_0;
    u32 f_4;
    u64 f_8;
};
struct unk_00b308e0_a0 {
    char pad_0[8];
    u32 f_8;
    unk_00b308e0_a0_c* f_c;
};
void fn_00b308e0(unk_00b308e0_a0* a0, int a1) {
    a0->f_c->f_8 = (u64)(a0->f_8);
    a0->f_c->f_0 = (u32)(a1);
    a0->f_c->f_4 = (u32)(128);
}

}
