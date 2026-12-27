// flags -O2
#include "wkc2.h"

extern "C" {

int fn_002e4124(u32);
void fn_00321c7c(void*, void*);
int fn_0032211c(void*);
int fn_0040ba84(u32);
void fn_00bc56f0(void*, float);

struct unk_0013e928_gm6308;
struct unk_0013e928_gm6324;
struct unk_0013e928_a0_14;
struct unk_0013e928_gm6308_0;
struct unk_0013e928_gm6324_0;
struct unk_0013e928_gm6324_0_6c;
struct unk_0013e928_gm6324_0_6c_8;
struct unk_0013e928_gm6324_0_6c_8_128;
struct unk_0013e928_gm6324_0_6c_8_128_8;
struct unk_0013e928_gm6308 {
    unk_0013e928_gm6308_0* f_0;
};
struct unk_0013e928_gm6324 {
    unk_0013e928_gm6324_0* f_0;
};
struct unk_0013e928_a0_14 {
    u32 f_0;
    u8 f_4;
};
struct unk_0013e928_gm6308_0 {
    u32 f_0;
    char pad_4[140];
    u32 f_90;
};
struct unk_0013e928_gm6324_0 {
    char pad_0[108];
    unk_0013e928_gm6324_0_6c* f_6c;
};
struct unk_0013e928_gm6324_0_6c {
    char pad_0[8];
    unk_0013e928_gm6324_0_6c_8* f_8;
};
struct unk_0013e928_gm6324_0_6c_8 {
    char pad_0[260];
    u32 f_104;
    char pad_108[32];
    unk_0013e928_gm6324_0_6c_8_128* f_128;
};
struct unk_0013e928_gm6324_0_6c_8_128 {
    char pad_0[8];
    unk_0013e928_gm6324_0_6c_8_128_8* f_8;
};
struct unk_0013e928_gm6324_0_6c_8_128_8 {
    char pad_0[408];
    u32 f_198;
};
struct unk_0013e928_a0 {
    char pad_0[20];
    unk_0013e928_a0_14* f_14;
};
extern unk_0013e928_gm6308 g_0013e928_0;
extern unk_0013e928_gm6324 g_0013e928_1;
int fn_0013e928(unk_0013e928_a0* a0) {
    void* t0;
    int t1;
    int t4;
    unk_0013e928_a0_14* v0;
    unk_0013e928_gm6324_0_6c_8* v1;
    u32 v2;
    u32 v3;
    unk_0013e928_gm6324_0_6c_8_128* v4;
    int v7;
    int v9;
    int v12;
    v0 = (unk_0013e928_a0_14*)(a0->f_14);
    t0 = (void*)fn_002e4124((u32)((&g_0013e928_0)->f_0->f_0));
    v1 = (unk_0013e928_gm6324_0_6c_8*)((&g_0013e928_1)->f_0->f_6c->f_8);
    t1 = fn_0040ba84((u32)((&g_0013e928_1)->f_0->f_6c->f_8->f_104));
    v2 = (u32)(v0->f_0);
    if ((int)((&g_0013e928_0)->f_0->f_90) != (int)(0)) {
        if ((int)(t0) != (int)(0)) {
            v3 = (u32)((&g_0013e928_0)->f_0->f_90);
            fn_00321c7c((void*)(t0), (void*)((int)(t1) - (int)(v2)));
            fn_00bc56f0((void*)(v3), (float)((float)(u32)((int)(t1) - (int)(v2))));
            v4 = (unk_0013e928_gm6324_0_6c_8_128*)(v1->f_128);
            if ((int)(v0->f_4) != (int)(0)) {
                if ((int)(v4->f_8) != (int)(0)) {
                    v4->f_8->f_198 = (u32)(v0->f_0);
                }
                t4 = fn_0032211c((void*)(t0));
                FIELD(u8, t0, 330) = (u8)(1);
                v7 = (int)(t4);
            } else {
                v7 = (int)(t0);
            }
            v9 = (int)(v7);
        } else {
            v9 = (int)(t0);
        }
        v12 = (int)(v9);
    } else {
        v12 = (int)(t1);
    }
    return (int)(v12);
}

}
