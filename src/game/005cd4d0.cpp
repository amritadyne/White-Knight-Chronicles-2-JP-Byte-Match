#include "wkc2.h"
extern "C" {



struct unk_005cd4d0_l;
struct unk_005cd4d0_g1cd4;
struct unk_005cd4d0_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
};
struct unk_005cd4d0_g1cd4 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
};
extern unk_005cd4d0_g1cd4 g_011b63d8[];
struct lt_005cd4d0_l { float x[8]; };
extern "C" float fn_005cd4d0(int a0, int a1) {
    lt_005cd4d0_l l;
    l = *(lt_005cd4d0_l*)(&g_011b63d8[2]);
    return (float)(l.x[(int)(a1)]);
}
}
