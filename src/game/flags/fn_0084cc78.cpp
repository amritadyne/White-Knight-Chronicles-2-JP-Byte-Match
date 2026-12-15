#include "wkc2.h"

extern "C" {

int fn_00bc8da0(u32, u32, int, int, u16);

struct unk_0084cc78_a0_24;
struct unk_0084cc78_a0_24 {
    char pad_0[4520];
    u64 f_11a8;
};
struct unk_0084cc78_a0 {
    char pad_0[36];
    unk_0084cc78_a0_24* f_24;
    char pad_28[816];
    u32 f_358;
    u32 f_35c;
    char pad_360[84];
    u32 f_3b4;
    char pad_3b8[24];
    u16 f_3d0;
};
int fn_0084cc78(unk_0084cc78_a0* a0) {
    int t0;
    a0->f_24->f_11a8 = (u64)(((((unsigned long long)(((((unsigned long long)(a0->f_24->f_11a8) << 12) | ((unsigned long long)(a0->f_24->f_11a8) >> 52)) & 0x7fffffffffffffffULL)) << 52) | ((unsigned long long)(((((unsigned long long)(a0->f_24->f_11a8) << 12) | ((unsigned long long)(a0->f_24->f_11a8) >> 52)) & 0x7fffffffffffffffULL)) >> 12)) & 0xffffffffffffffffULL));
    if ((int)(a0->f_3d0) != (int)(0)) {
        t0 = fn_00bc8da0((u32)(a0->f_35c), (u32)(a0->f_358), (int)(1054), (int)(3), (u16)((u16)a0->f_3d0));
        a0->f_3d0 = (u16)(0);
    }
    a0->f_3b4 = (u32)((((u32)((((u32)(a0->f_3b4) << 1) | ((u32)(a0->f_3b4) >> 31)) & 0x7fffffff) << 31) | ((u32)((((u32)(a0->f_3b4) << 1) | ((u32)(a0->f_3b4) >> 31)) & 0x7fffffff) >> 1)) & 0xffffffff);
    return (int)(1);
}

}
