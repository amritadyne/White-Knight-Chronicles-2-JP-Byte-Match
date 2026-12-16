#include "wkc2.h"

extern "C" {


struct unk_0048e1a0_gm770;
struct unk_0048e1a0_gm770_0;
struct unk_0048e1a0_gm770 {
    unk_0048e1a0_gm770_0* f_0;
};
struct unk_0048e1a0_gm770_0 {
    char pad_0[24];
    u32 f_18;
    u32 f_1c;
    char pad_20[4];
    u32 f_24;
};
extern unk_0048e1a0_gm770 g_0048e1a0_0;
int fn_0048e1a0(void) {
    if ((int)((&g_0048e1a0_0)->f_0->f_24) != (int)(0)) {
        if ((int)((&g_0048e1a0_0)->f_0->f_1c) == (int)(0)) {
            return (int)(0);
        }
        return (int)((int)((u32)((u32)(__builtin_abs((int)((&g_0048e1a0_0)->f_0->f_18)) + -1) >> 31) ^ 0x1));
    }
    return (int)(0);
}

}
