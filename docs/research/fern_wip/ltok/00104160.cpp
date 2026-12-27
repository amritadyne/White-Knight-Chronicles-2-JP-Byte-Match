// flags -O2
#include "wkc2.h"

extern "C" {

u32 fn_003f47c0(u32);
int fn_003f47dc(u32);

struct unk_00104160_gm69ac;
struct unk_00104160_gm69ac_0;
struct unk_00104160_gm69ac_0_6c;
struct unk_00104160_gm69ac_0_6c_8;
struct unk_00104160_gm69ac {
    unk_00104160_gm69ac_0* f_0;
};
struct unk_00104160_gm69ac_0 {
    char pad_0[108];
    unk_00104160_gm69ac_0_6c* f_6c;
};
struct unk_00104160_gm69ac_0_6c {
    char pad_0[8];
    unk_00104160_gm69ac_0_6c_8* f_8;
};
struct unk_00104160_gm69ac_0_6c_8 {
    char pad_0[284];
    u32 f_11c;
};
extern unk_00104160_gm69ac g_00104160_0;
void* fn_00104160(void) {
    int t0;
    int t1;
    u32 v0;
    int v12;
    int v13;
    int v14;
    v0 = (u32)((&g_00104160_0)->f_0->f_6c->f_8->f_11c);
    t0 = fn_003f47c0((u32)(v0));
    v12 = (int)(0);
    v13 = (int)(0);
    v14 = (int)(t0);
    while ((t1 = fn_003f47dc((u32)(v0)), (int)((u32)(t1) & 0xffff) > (int)(v13))) {
        if ((int)(v14) == (int)(0)) {
            v13 = (int)(v13 + 1);
            break;
        }
        v12 = (int)((int)(v12) + (int)((u32)(-(int)(FIELD(u8, v14, 68))) >> 31));
        v13 = (int)(v13 + 1);
        v14 = (int)((char*)v14 + 72);
    }
    return (void*)(v12);
}

}
