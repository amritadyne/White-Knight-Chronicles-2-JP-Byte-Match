#include "wkc2.h"

extern "C" {

void fn_00044168(void*, u32, u32, float);
void fn_00bc6770(void*, int);

struct unk_00629a5c_g2cf0;
struct unk_00629a5c_g2cf0_0;
struct unk_00629a5c_g2cf0_0_c0;
struct unk_00629a5c_g2cf0 {
    unk_00629a5c_g2cf0_0* f_0;
};
struct unk_00629a5c_g2cf0_0 {
    char pad_0[192];
    unk_00629a5c_g2cf0_0_c0* f_c0;
};
struct unk_00629a5c_g2cf0_0_c0 {
    char pad_0[4427];
    u8 f_114b;
};
struct unk_00629a5c_a0 {
    char pad_0[132];
    u32 f_84;
    char pad_88[12];
    u32 f_94;
    char pad_98[48];
    u32 f_c8;
};
struct unk_00629a5c_a1 {
    char pad_0[404];
    u32 f_194;
};
extern unk_00629a5c_g2cf0 g_00629a5c_0;
int fn_00629a5c(unk_00629a5c_a0* a0, unk_00629a5c_a1* a1) {
    u32 v0;
    if ((int)(((u32)(a0->f_c8) >> 27) & 0x1) != (int)(0)) {
        if ((int)((&g_00629a5c_0)->f_0->f_c0) != (int)(0)) {
            if ((int)((int)FIELD(BF8, (&g_00629a5c_0)->f_0->f_c0, 4427).b6) == (int)(0)) {
                return (int)(1);
            }
            fn_00bc6770((void*)((&g_00629a5c_0)->f_0->f_c0), (int)(1));
            a0->f_c8 = (u32)((((u32)((((u32)(a0->f_c8) << 4) | ((u32)(a0->f_c8) >> 28)) & 0x7fffffff) << 28) | ((u32)((((u32)(a0->f_c8) << 4) | ((u32)(a0->f_c8) >> 28)) & 0x7fffffff) >> 4)) & 0xffffffff);
            v0 = (u32)(a1->f_194);
            fn_00044168((void*)(a1), (u32)(v0), (u32)(a0->f_84), (float)(1.0f));
            fn_00044168((void*)(a1), (u32)(v0), (u32)(a0->f_94), (float)(1.0f));
            return (int)(1);
        }
    }
    return (int)(1);
}

}
