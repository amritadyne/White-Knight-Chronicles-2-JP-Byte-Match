// flags -O2
#include "wkc2.h"

extern "C" {

int fn_0003f9e4(void*);
void* fn_0003faac(void*);
bool fn_000769b4(void*, void*, int, int, int, int, u32);

struct unk_001bf158_gm5038;
struct unk_001bf158_gm5038 {
    char pad_0[28];
    u32 f_1c;
    char pad_20[520];
    u32 f_228;
};
struct unk_001bf158_a0 {
    char pad_0[8];
    u8 f_8;
};
extern unk_001bf158_gm5038 g_001bf158_0;
extern char g_001bf158_1[];
int fn_001bf158(unk_001bf158_a0* a0) {
    void* t0;
    int t1;
    int t2;
    void* v0;
    int v2;
    int v3;
    int v7;
    if ((int)((&g_001bf158_0)->f_1c) != (int)(0)) {
        t0 = fn_0003faac((void*)(a0));
        t1 = fn_0003f9e4((void*)((&a0->f_8)));
        v0 = (void*)((int)((u32)((&g_001bf158_0)->f_228) * 56) + (int)((&g_001bf158_0)->f_1c));
        t2 = fn_000769b4((void*)(g_001bf158_1), (void*)(t0), (int)(0), (int)(-1), (int)(0), (int)(0), (u32)((&g_001bf158_0)->f_1c));
        FIELD(u32, v0, 40) = (u32)(t1);
        v2 = (int)((int)((u32)(t1) * 56) + (int)((&g_001bf158_0)->f_1c));
        FIELD(u32, v0, 0) = (u32)(t2);
        v3 = (int)(FIELD(u32, v2, 40) + 1);
        FIELD(u32, v0, 44) = (u32)(FIELD(u32, v2, 40));
        FIELD(u32, v2, 40) = (u32)(v3);
        FIELD(u32, v0, 52) = (u32)(0);
        FIELD(u32, v0, 48) = (u32)(0);
        (&g_001bf158_0)->f_228 = (u32)((&g_001bf158_0)->f_228 + 1);
        v7 = (int)(1);
    } else {
        v7 = (int)(0);
    }
    return (int)(v7);
}

}
