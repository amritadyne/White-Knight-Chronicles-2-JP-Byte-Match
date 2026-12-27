// flags -O2
#include "wkc2.h"

extern "C" {

float fn_0004fbe4(void*, u32, u32, float, float, int);
bool fn_004b3b24(void*);

struct unk_0081d018_g7e18;
struct unk_0081d018_g7e18_0;
struct unk_0081d018_g7e18_0_6c;
struct unk_0081d018_g7e18_0_6c_8;
struct unk_0081d018_g7e18 {
    unk_0081d018_g7e18_0* f_0;
};
struct unk_0081d018_g7e18_0 {
    char pad_0[108];
    unk_0081d018_g7e18_0_6c* f_6c;
};
struct unk_0081d018_g7e18_0_6c {
    char pad_0[8];
    unk_0081d018_g7e18_0_6c_8* f_8;
};
struct unk_0081d018_g7e18_0_6c_8 {
    char pad_0[60];
    u32 f_3c;
};
struct unk_0081d018_a0 {
    char pad_0[116];
    u32 f_74;
    u32 f_78;
    u32 f_7c;
    u32 f_80;
    u32 f_84;
    char pad_88[4];
    u32 f_8c;
    u32 f_90;
    char pad_94[33];
    u8 f_b5;
};
struct unk_0081d018_a1 {
    char pad_0[404];
    u32 f_194;
};
extern unk_0081d018_g7e18 g_0081d018_0;
void fn_0081d018(unk_0081d018_a0* a0, unk_0081d018_a1* a1, float f0) {
    float t5;
    int t7;
    u32 v0;
    int v1;
    void* v26;
    int v38;
    if ((int)(a1) != (int)(0)) {
        v0 = (u32)(a1->f_194);
        fn_0004fbe4((void*)(a1), (u32)(v0), (u32)(a0->f_74), (float)(0.0f), (float)(0.05000000074505806f), (int)(1));
        fn_0004fbe4((void*)(a1), (u32)(v0), (u32)(a0->f_78), (float)(0.0f), (float)(0.05000000074505806f), (int)(1));
        fn_0004fbe4((void*)(a1), (u32)(v0), (u32)(a0->f_7c), (float)(0.0f), (float)(0.05000000074505806f), (int)(1));
        fn_0004fbe4((void*)(a1), (u32)(v0), (u32)(a0->f_80), (float)(0.0f), (float)(0.05000000074505806f), (int)(1));
        fn_0004fbe4((void*)(a1), (u32)(v0), (u32)(a0->f_84), (float)(0.0f), (float)(0.05000000074505806f), (int)(1));
        t5 = fn_0004fbe4((void*)(a1), (u32)(v0), (u32)(116), (float)(0.0f), (float)(0.05000000074505806f), (int)(1));
        for (v1 = 0; v1 < 4; v1++) {
            fn_0004fbe4((void*)(a1), (u32)(v0), (u32)((char*)a0->f_8c + (int)(v1) * 1), (float)(0.0f), (float)(0.05000000074505806f), (int)(1));
        }
        if ((int)((&g_0081d018_0)->f_0->f_6c) != (int)(0)) {
            if ((int)((&g_0081d018_0)->f_0->f_6c->f_8->f_3c) == (int)(0)) {
            } else {
                v26 = (void*)((&g_0081d018_0)->f_0->f_6c->f_8->f_3c);
                v38 = (int)(0);
                for (;;) {
                    t7 = fn_004b3b24((void*)(v26));
                    if ((u32)(v38) >= (u32)(t7)) {
                        v38 = (int)(v38 + 1);
                        break;
                    }
                    fn_0004fbe4((void*)(a1), (u32)(v0), (u32)((int)(v38) + (int)(a0->f_90)), (float)(0.0f), (float)(0.05000000074505806f), (int)(1));
                    v38 = (int)(v38 + 1);
                }
                a0->f_b5 = (u8)(1);
            }
        }
    }
}

}
