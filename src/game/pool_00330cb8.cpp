#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; bv_ret_s12(int); bv_ret_s12() {} };
int fn_0002b8ec(bv_ret_s12, void*, int);
int fn_000368d4(void*, int);

struct unk_00330cb8_a0_4;
struct unk_00330cb8_a0_30;
struct unk_00330cb8_a0_34;
struct unk_00330cb8_a0_4 {
    char pad_0[272];
    u32 f_110;
};
struct unk_00330cb8_a0_30 {
    char pad_0[52];
    u8 f_34;
    char pad_35[27];
    u8 f_50;
};
struct unk_00330cb8_a0_34 {
    char pad_0[52];
    u8 f_34;
    char pad_35[27];
    u8 f_50;
};
struct unk_00330cb8_a0 {
    char pad_0[4];
    unk_00330cb8_a0_4* f_4;
    char pad_8[40];
    unk_00330cb8_a0_30* f_30;
    unk_00330cb8_a0_34* f_34;
};
void fn_00330cb8(unk_00330cb8_a0* a0) {
    int t3;
    int t4;
    int t7;
    int t8;
    unk_00330cb8_a0_30* v0;
    unk_00330cb8_a0_34* v4;
    bv_ret_s12 k24 = bv_ret_s12((int)((int)a0->f_4->f_110));
    if ((int)(a0->f_30) != (int)(0)) {
        v0 = (unk_00330cb8_a0_30*)(a0->f_30);
        fn_000368d4((void*)((char*)a0->f_30 + 24), (int)(1));
        fn_000368d4((void*)((&v0->f_34)), (int)(1));
        t3 = fn_000368d4((void*)((&v0->f_50)), (int)(1));
        if ((int)(a0->f_30) != (int)(0)) {
            t4 = fn_0002b8ec(k24, (void*)(a0->f_30), (int)(8704));
        }
    }
    if ((int)(a0->f_34) != (int)(0)) {
        v4 = (unk_00330cb8_a0_34*)(a0->f_34);
        fn_000368d4((void*)((char*)a0->f_34 + 24), (int)(1));
        fn_000368d4((void*)((&v4->f_34)), (int)(1));
        t7 = fn_000368d4((void*)((&v4->f_50)), (int)(1));
        if ((int)(a0->f_34) != (int)(0)) {
            t8 = fn_0002b8ec(k24, (void*)(a0->f_34), (int)(8704));
        } else {
        }
    } else {
    }
    a0->f_30 = (unk_00330cb8_a0_30*)(0);
    return;
}

}
