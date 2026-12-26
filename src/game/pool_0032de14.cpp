#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
int fn_0002b8ec(bv_ret_s12, void*, int);
void fn_000368d4(void*, int);

struct unk_0032de14_a0_c;
struct unk_0032de14_a0_4;
struct unk_0032de14_a0_c {
    char pad_0[52];
    u8 f_34;
    char pad_35[27];
    u8 f_50;
};
struct unk_0032de14_a0_4 {
    char pad_0[272];
    u32 f_110;
};
struct unk_0032de14_a0 {
    char pad_0[4];
    unk_0032de14_a0_4* f_4;
    char pad_8[4];
    unk_0032de14_a0_c* f_c;
};
void fn_0032de14(unk_0032de14_a0* a0) {
    int t4;
    unk_0032de14_a0_c* v0;
    int v1;
    bv_ret_s12 k12 = fn_0002b48c((int)((int)a0->f_4->f_110));
    if ((int)(a0->f_c) != (int)(0)) {
        v0 = (unk_0032de14_a0_c*)(a0->f_c);
        fn_000368d4((void*)((char*)a0->f_c + 24), (int)(1));
        fn_000368d4((void*)((&v0->f_34)), (int)(1));
        fn_000368d4((void*)((&v0->f_50)), (int)(1));
        if ((int)(a0->f_c) != (int)(0)) {
            t4 = fn_0002b8ec(k12, (void*)(a0->f_c), (int)(8704));
            v1 = (int)(t4);
        } else {
            v1 = (int)(a0->f_c);
        }
    } else {
    }
    return;
}

}
