#include "wkc2.h"

extern "C" {

int fn_008032a4(void*);

struct unk_00606d9c_g2898;
struct unk_00606d9c_g2898_0;
struct unk_00606d9c_g2898_0_68;
struct unk_00606d9c_g2898 {
    unk_00606d9c_g2898_0* f_0;
};
struct unk_00606d9c_g2898_0 {
    char pad_0[104];
    unk_00606d9c_g2898_0_68* f_68;
};
struct unk_00606d9c_g2898_0_68 {
    char pad_0[4];
    u32 f_4;
};
struct unk_00606d9c_a0 {
    char pad_0[180];
    u32 f_b4;
    u32 f_b8;
};
extern unk_00606d9c_g2898 g_00606d9c_0;
int fn_00606d9c(unk_00606d9c_a0* a0) {
    int t0;
    if ((int)(((u32)(a0->f_b4) >> 30) & 0x1) == (int)(0)) {
        a0->f_b8 = (u32)(1);
    }
    if ((int)((&g_00606d9c_0)->f_0->f_68) != (int)(0)) {
        if ((int)((&g_00606d9c_0)->f_0->f_68->f_4) != (int)(0)) {
            t0 = fn_008032a4((void*)((&g_00606d9c_0)->f_0->f_68->f_4));
        }
    }
    return (int)(2);
}

}
