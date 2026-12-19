#include "wkc2.h"

extern "C" {

int fn_00bc7cc0(int);

struct unk_00606cf0_g288c;
struct unk_00606cf0_g288c_0;
struct unk_00606cf0_g288c_0_80;
struct unk_00606cf0_g288c {
    unk_00606cf0_g288c_0* f_0;
};
struct unk_00606cf0_g288c_0 {
    char pad_0[128];
    unk_00606cf0_g288c_0_80* f_80;
};
struct unk_00606cf0_g288c_0_80 {
    char pad_0[861152];
    u32 f_d23e0;
};
struct unk_00606cf0_a0 {
    char pad_0[180];
    u32 f_b4;
};
extern unk_00606cf0_g288c g_00606cf0_0;
int fn_00606cf0(unk_00606cf0_a0* a0) {
    int t0;
    int t1;
    if ((int)((&g_00606cf0_0)->f_0->f_80) != (int)(0)) {
        if ((int)((&g_00606cf0_0)->f_0->f_80->f_d23e0) == (int)(0)) {
        } else {
            return (int)(2);
        }
    }
    if ((int)(((u32)(a0->f_b4) >> 30) & 0x1) != (int)(0)) {
        t0 = fn_00bc7cc0((int)(0));
        if ((int)((u32)(t0) & 0xff) == (int)(0)) {
            return (int)(4);
        }
    } else {
        t1 = fn_00bc7cc0((int)(1));
        if ((int)((u32)(t1) & 0xff) == (int)(0)) {
            return (int)(4);
        }
    }
    return (int)(3);
}

}
