#include "wkc2.h"

extern "C" {


struct unk_0048e298_gm770;
struct unk_0048e298_gm770_0;
struct unk_0048e298_gm770 {
    unk_0048e298_gm770_0* f_0;
};
struct unk_0048e298_gm770_0 {
    char pad_0[72];
    u32 f_48;
    char pad_4c[16];
    u32 f_5c;
    u32 f_60;
};
extern unk_0048e298_gm770 g_0048e298_0;
int fn_0048e298(void) {
    if ((int)((&g_0048e298_0)->f_0->f_60) != (int)(0)) {
        if ((int)((&g_0048e298_0)->f_0->f_5c) == (int)(0)) {
            return (int)(0);
        }
        return (int)((int)((u32)((u32)(__builtin_abs((int)((&g_0048e298_0)->f_0->f_48)) + -1) >> 31) ^ 0x1));
    }
    return (int)(0);
}

}
