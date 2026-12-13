#include "wkc2.h"

extern "C" {

int fn_003db65c(u32, u32);

struct unk_00421c84_gmc78;
struct unk_00421c84_gmc78_0;
struct unk_00421c84_gmc78_0_6c;
struct unk_00421c84_gmc78_0_6c_8;
struct unk_00421c84_gmc78 {
    unk_00421c84_gmc78_0* f_0;
};
struct unk_00421c84_gmc78_0 {
    char pad_0[108];
    unk_00421c84_gmc78_0_6c* f_6c;
};
struct unk_00421c84_gmc78_0_6c {
    char pad_0[8];
    unk_00421c84_gmc78_0_6c_8* f_8;
};
struct unk_00421c84_gmc78_0_6c_8 {
    char pad_0[264];
    u32 f_108;
};
struct unk_00421c84_a1 {
    char pad_0[4];
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
extern unk_00421c84_gmc78 g_00421c84_0;
void* fn_00421c84(int a0, unk_00421c84_a1* a1, int a2) {
    int t0;
    if (a1 == 0) {
        return (void*)(0);
    }
    if ((u32)(a1->f_c) <= (u32)((u32)(a2) & 0xff)) {
        return (void*)(0);
    }
    t0 = fn_003db65c((u32)((&g_00421c84_0)->f_0->f_6c->f_8->f_108), (u32)(a1->f_4));
    if ((u32)((u32)(a2) & 0xff) >= (u32)((u32)(t0) & 0xff)) {
        return (void*)(0);
    }
    if ((int)(a1->f_8) == (int)(0)) {
        return (void*)(0);
    }
    return (void*)(FIELD(u32, (int)((u32)((u32)(a2) & 0xff) << 2) + (int)(a1->f_8), 0));
}

}
