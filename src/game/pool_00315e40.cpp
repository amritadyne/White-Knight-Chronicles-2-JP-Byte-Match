#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
int fn_0002b8ec(bv_ret_s12, void*, int);
int fn_000368d4(void*, int);

struct unk_00315e40_a0_4;
struct unk_00315e40_a0_30;
struct unk_00315e40_a0_4 {
    char pad_0[272];
    u32 f_110;
};
struct unk_00315e40_a0_30 {
    char pad_0[52];
    u8 f_34;
    char pad_35[27];
    u8 f_50;
};
struct unk_00315e40_a0 {
    char pad_0[4];
    unk_00315e40_a0_4* f_4;
    char pad_8[40];
    unk_00315e40_a0_30* f_30;
};
void fn_00315e40(unk_00315e40_a0* a0) {
    int t3;
    int t4;
    unk_00315e40_a0_30* v0;
    bv_ret_s12 k12 = fn_0002b48c((int)((int)a0->f_4->f_110));
    v0 = (unk_00315e40_a0_30*)(a0->f_30);
    fn_000368d4((void*)((char*)a0->f_30 + 24), (int)(1));
    fn_000368d4((void*)((&v0->f_34)), (int)(1));
    t3 = fn_000368d4((void*)((&v0->f_50)), (int)(1));
    if ((int)(a0->f_30) != (int)(0)) {
        t4 = fn_0002b8ec(k12, (void*)(a0->f_30), (int)(8704));
    }
    a0->f_30 = (unk_00315e40_a0_30*)(0);
}

}
