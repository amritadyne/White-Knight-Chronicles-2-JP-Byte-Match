#include "wkc2.h"

extern "C" {

int fn_003db554(void*, u32);

struct unk_0041fb08_gmcac;
struct unk_0041fb08_gmcac_0;
struct unk_0041fb08_gmcac_0_6c;
struct unk_0041fb08_gmcac_0_6c_8;
struct unk_0041fb08_gmcac {
    unk_0041fb08_gmcac_0* f_0;
};
struct unk_0041fb08_gmcac_0 {
    char pad_0[108];
    unk_0041fb08_gmcac_0_6c* f_6c;
};
struct unk_0041fb08_gmcac_0_6c {
    char pad_0[8];
    unk_0041fb08_gmcac_0_6c_8* f_8;
};
struct unk_0041fb08_gmcac_0_6c_8 {
    char pad_0[228];
    u32 f_e4;
    char pad_e8[32];
    u32 f_108;
};
struct unk_0041fb08_a1 {
    char pad_0[4];
    u32 f_4;
};
extern unk_0041fb08_gmcac g_0041fb08_0;
int fn_0041fb08(int a0, unk_0041fb08_a1* a1) {
    int t0;
    u32 v0;
    int v2;
    int v4;
    int v6;
    int v7;
    if ((int)((&g_0041fb08_0)->f_0->f_6c) != (int)(0)) {
        if ((int)((&g_0041fb08_0)->f_0->f_6c->f_8) != (int)(0)) {
            v0 = (u32)((&g_0041fb08_0)->f_0->f_6c->f_8->f_108);
            if ((int)((&g_0041fb08_0)->f_0->f_6c->f_8->f_e4) != (int)(0)) {
                if ((int)((&g_0041fb08_0)->f_0->f_6c->f_8->f_108) != (int)(0)) {
                    t0 = fn_003db554((void*)(v0), (u32)(a1->f_4));
                    v2 = (int)(((u32)(t0) >> 5) & 0x1);
                } else {
                    v2 = (int)(0);
                }
                v4 = (int)(v2);
            } else {
                v4 = (int)(0);
            }
            v6 = (int)(v4);
        } else {
            v6 = (int)(0);
        }
        v7 = (int)(v6);
    } else {
        v7 = (int)(0);
    }
    return (int)(v7);
}

}
