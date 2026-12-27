// flags -O2
#include "wkc2.h"

extern "C" {

u32 fn_003f49ac(u32);

struct unk_003240e0_gm1dec;
struct unk_003240e0_gm1dec_0;
struct unk_003240e0_gm1dec_0_6c;
struct unk_003240e0_gm1dec_0_6c_8;
struct unk_003240e0_gm1dec {
    unk_003240e0_gm1dec_0* f_0;
};
struct unk_003240e0_gm1dec_0 {
    char pad_0[108];
    unk_003240e0_gm1dec_0_6c* f_6c;
};
struct unk_003240e0_gm1dec_0_6c {
    char pad_0[8];
    unk_003240e0_gm1dec_0_6c_8* f_8;
};
struct unk_003240e0_gm1dec_0_6c_8 {
    char pad_0[284];
    u32 f_11c;
};
extern unk_003240e0_gm1dec g_003240e0_0;
int fn_003240e0(void) {
    int t0;
    int v1;
    t0 = fn_003f49ac((u32)((&g_003240e0_0)->f_0->f_6c->f_8->f_11c));
    if ((u32)(t0) < (u32)(t0 + 1920)) {
        v1 = (int)(t0);
        for (;;) {
            if ((int)(FIELD(u32, v1, 0)) < (int)(0)) {
                if ((int)(((u32)(FIELD(u32, v1, 0)) >> 18) & 0x1) == (int)(0)) {
                    return (int)(0);
                }
            }
            v1 = (int)((char*)v1 + 120);
            if ((u32)(t0 + 1920) <= (u32)(v1)) {
                break;
            }
        }
    }
    return (int)(1);
}

}
