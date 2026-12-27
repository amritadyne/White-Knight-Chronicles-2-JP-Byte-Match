// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00115e00(u32, u32, int, u32);
int fn_003f4c58(u32);

struct unk_0013cff4_gm6324;
struct unk_0013cff4_a0_14;
struct unk_0013cff4_gm6324_0;
struct unk_0013cff4_gm6324_0_6c;
struct unk_0013cff4_gm6324_0_6c_8;
struct unk_0013cff4_gm6324 {
    unk_0013cff4_gm6324_0* f_0;
};
struct unk_0013cff4_a0_14 {
    u16 f_0;
    u16 f_2;
};
struct unk_0013cff4_gm6324_0 {
    char pad_0[108];
    unk_0013cff4_gm6324_0_6c* f_6c;
    char pad_70[16];
    u32 f_80;
};
struct unk_0013cff4_gm6324_0_6c {
    char pad_0[8];
    unk_0013cff4_gm6324_0_6c_8* f_8;
};
struct unk_0013cff4_gm6324_0_6c_8 {
    char pad_0[284];
    u32 f_11c;
};
struct unk_0013cff4_a0 {
    char pad_0[20];
    unk_0013cff4_a0_14* f_14;
};
extern unk_0013cff4_gm6324 g_0013cff4_0;
void fn_0013cff4(unk_0013cff4_a0* a0) {
    void* t0;
    int t1;
    u16 v0;
    u16 v1;
    v0 = (u16)((u16)(u32)(a0)->f_14->f_2);
    v1 = (u16)((u16)(u32)(a0)->f_14->f_0);
    t0 = (void*)fn_003f4c58((u32)((&g_0013cff4_0)->f_0->f_6c->f_8->f_11c));
    if ((int)(t0) != (int)(0)) {
        FIELD(u32, t0, 116) = (u32)((u32)((((u32)((((u32)(FIELD(u32, t0, 116)) << 8) | ((u32)(FIELD(u32, t0, 116)) >> 24)) & 0x7fffffff) << 24) | ((u32)((((u32)(FIELD(u32, t0, 116)) << 8) | ((u32)(FIELD(u32, t0, 116)) >> 24)) & 0x7fffffff) >> 8)) & 0xffffffff) | (u32)((u32)((u32)((unsigned long long)(-(long long)(int)((int)(v1))) >> 63)) << 23));
        t1 = fn_00115e00((u32)((&g_0013cff4_0)->f_0->f_80), (u32)((u32)((unsigned long long)(-(long long)(int)((int)(v1))) >> 63)), (int)(0), (u32)((u32)((unsigned long long)(-(long long)(int)((int)(v0))) >> 63)));
    }
}

}
