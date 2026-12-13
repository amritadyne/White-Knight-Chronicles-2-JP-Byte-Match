#include "wkc2.h"

extern "C" {

int fn_0003f9e4(int);

struct unk_0033d3e8_gm1b78;
struct unk_0033d3e8_gm1b78_0;
struct unk_0033d3e8_gm1b78_0_6c;
struct unk_0033d3e8_gm1b78_0_6c_8;
struct unk_0033d3e8_gm1b78_0_6c_8_110;
struct unk_0033d3e8_gm1b78_0_6c_8_110_4;
struct unk_0033d3e8_gm1b78 {
    unk_0033d3e8_gm1b78_0* f_0;
};
struct unk_0033d3e8_gm1b78_0 {
    char pad_0[108];
    unk_0033d3e8_gm1b78_0_6c* f_6c;
};
struct unk_0033d3e8_gm1b78_0_6c {
    char pad_0[8];
    unk_0033d3e8_gm1b78_0_6c_8* f_8;
};
struct unk_0033d3e8_gm1b78_0_6c_8 {
    char pad_0[272];
    unk_0033d3e8_gm1b78_0_6c_8_110* f_110;
};
struct unk_0033d3e8_gm1b78_0_6c_8_110 {
    char pad_0[4];
    unk_0033d3e8_gm1b78_0_6c_8_110_4* f_4;
};
struct unk_0033d3e8_gm1b78_0_6c_8_110_4 {
    char pad_0[132];
    u32 f_84;
};
extern unk_0033d3e8_gm1b78 g_0033d3e8_0;
int fn_0033d3e8(int a0) {
    int t0;
    unk_0033d3e8_gm1b78_0_6c_8_110* v0;
    v0 = (unk_0033d3e8_gm1b78_0_6c_8_110*)((&g_0033d3e8_0)->f_0->f_6c->f_8->f_110);
    t0 = fn_0003f9e4((int)(a0));
    v0->f_4->f_84 = (u32)((u32)((((u32)((((u32)(v0->f_4->f_84) << 8) | ((u32)(v0->f_4->f_84) >> 24)) & 0x7fffffff) << 24) | ((u32)((((u32)(v0->f_4->f_84) << 8) | ((u32)(v0->f_4->f_84) >> 24)) & 0x7fffffff) >> 8)) & 0xffffffff) | (u32)(((u32)(-__builtin_abs((int)(t0))) >> 8) & 0x800000));
    return (int)(1);
}

}
