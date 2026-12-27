// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_003d11f8(u32, u32, int);
void* fn_004357a0(void*, void*, u32);
void* fn_0044a924(void*, u32);
u32 fn_00bc5700(u32, void*, void*, int, int, int);

struct unk_0013ce9c_gm6308;
struct unk_0013ce9c_gm6324;
struct unk_0013ce9c_a0_14;
struct unk_0013ce9c_gm6308_0;
struct unk_0013ce9c_gm6324_0;
struct unk_0013ce9c_gm6324_0_6c;
struct unk_0013ce9c_gm6324_0_6c_8;
struct unk_0013ce9c_gm6308 {
    unk_0013ce9c_gm6308_0* f_0;
};
struct unk_0013ce9c_gm6324 {
    unk_0013ce9c_gm6324_0* f_0;
};
struct unk_0013ce9c_a0_14 {
    u32 f_0;
    u16 f_4;
    u8 f_6;
    u8 f_7;
};
struct unk_0013ce9c_gm6308_0 {
    char pad_0[216];
    u32 f_d8;
};
struct unk_0013ce9c_gm6324_0 {
    char pad_0[108];
    unk_0013ce9c_gm6324_0_6c* f_6c;
};
struct unk_0013ce9c_gm6324_0_6c {
    char pad_0[8];
    unk_0013ce9c_gm6324_0_6c_8* f_8;
};
struct unk_0013ce9c_gm6324_0_6c_8 {
    char pad_0[96];
    u32 f_60;
    u32 f_64;
    char pad_68[172];
    u32 f_114;
};
struct unk_0013ce9c_a0 {
    char pad_0[20];
    unk_0013ce9c_a0_14* f_14;
};
extern unk_0013ce9c_gm6324 g_0013ce9c_0;
extern unk_0013ce9c_gm6308 g_0013ce9c_1;
void* fn_0013ce9c(unk_0013ce9c_a0* a0) {
    void* t0;
    void* t1;
    int t2;
    void* t3;
    int t4;
    unk_0013ce9c_a0_14* v0;
    unk_0013ce9c_gm6324_0_6c_8* v1;
    u32 v2;
    v0 = (unk_0013ce9c_a0_14*)(a0->f_14);
    v1 = (unk_0013ce9c_gm6324_0_6c_8*)((&g_0013ce9c_0)->f_0->f_6c->f_8);
    t0 = fn_003d11f8((u32)((&g_0013ce9c_0)->f_0->f_6c->f_8->f_114), (u32)(a0->f_14->f_0), (int)(0));
    if ((int)(t0) != (int)(0)) {
        v2 = (u32)(v1->f_60);
        if ((int)(FIELD(u32, t0, 8)) != (int)(0)) {
            t1 = fn_004357a0((void*)(v1->f_64), (void*)(FIELD(u32, t0, 8)), (u32)(FIELD(u32, t0, 0)));
            t2 = fn_00bc5700((u32)((&g_0013ce9c_1)->f_0->f_d8), (void*)(t1), (void*)(t0), (int)((int)(signed char)(v0->f_6)), (int)((int)(signed char)(v0->f_7)), (int)((int)(short)(v0->f_4)));
            return (void*)(t2);
        }
        t3 = fn_0044a924((void*)(v2), (u32)(FIELD(u32, t0, 0)));
        t4 = fn_00bc5700((u32)((&g_0013ce9c_1)->f_0->f_d8), (void*)(t3), (void*)(t0), (int)((int)(signed char)(v0->f_6)), (int)((int)(signed char)(v0->f_7)), (int)((int)(short)(v0->f_4)));
        return (void*)(t4);
    }
    return (void*)(t0);
}

}
