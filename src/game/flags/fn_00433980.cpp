#include "wkc2.h"

extern "C" {


struct unk_00433980_gmbb4;
struct unk_00433980_gmbb4_0;
struct unk_00433980_gmbb4 {
    unk_00433980_gmbb4_0* f_0;
};
struct unk_00433980_gmbb4_0 {
    u16 f_0;
    char pad_2[26];
    u32 f_1c;
    u32 f_20;
};
extern unk_00433980_gmbb4 g_00433980_0;
int fn_00433980(void) {
    int v1;
    if ((int)(FIELD(u32, (int)((int)((u32)((&g_00433980_0)->f_0->f_1c) << 4) - (int)((u32)((&g_00433980_0)->f_0->f_1c) << 2)) + (int)((&g_00433980_0)->f_0->f_20), 4)) != (int)(0)) {
        FIELD(u8, (int)((int)((u32)((&g_00433980_0)->f_0->f_0) << 6) - (int)((u32)((&g_00433980_0)->f_0->f_0) << 2)) + (int)(FIELD(u32, (int)((int)((u32)((&g_00433980_0)->f_0->f_1c) << 4) - (int)((u32)((&g_00433980_0)->f_0->f_1c) << 2)) + (int)((&g_00433980_0)->f_0->f_20), 4)), 56) = (u8)(1);
        v1 = (int)(1);
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}

}
