#include "wkc2.h"

extern "C" {

void* fn_0003faac(void*);
int fn_001acf94(u32, void*);
void* fn_00bded98(void*);

struct unk_001be068_gm5038;
struct unk_001be068_gm5038_18;
struct unk_001be068_gm5038 {
    u32 f_0;
    char pad_4[16];
    u32 f_14;
    unk_001be068_gm5038_18* f_18;
};
struct unk_001be068_gm5038_18 {
    u32 f_0;
    u16 f_4;
};
extern unk_001be068_gm5038 g_001be068_0;
int fn_001be068(void* a0) {
    void* t0;
    int t1;
    void* t2;
    void* v0;
    int v4;
    int v7;
    if ((u32)((&g_001be068_0)->f_18->f_4) > (u32)((&g_001be068_0)->f_0)) {
        if ((int)((int)((u32)((&g_001be068_0)->f_0) << 6) + (int)((&g_001be068_0)->f_18->f_0)) != (int)(0)) {
            v0 = (void*)((int)((u32)((&g_001be068_0)->f_0) << 6) + (int)((&g_001be068_0)->f_18->f_0));
            t0 = fn_0003faac((void*)(a0));
            t1 = fn_001acf94((u32)((&g_001be068_0)->f_14), (void*)(t0));
            FIELD(u16, v0, 0) = (u16)(t1);
            t2 = fn_00bded98((void*)((&g_001be068_0)->f_14 + 8));
            if ((u32)((u32)(t1) & 0xffff) >= (u32)((u32)(FIELD(u32, t2, 12)) >> 18)) {
                FIELD(u16, v0, 0) = (u16)(-1);
            }
            v4 = (int)(1);
        } else {
            v4 = (int)(0);
        }
        v7 = (int)(v4);
    } else {
        v7 = (int)(0);
    }
    return (int)(v7);
}

}
