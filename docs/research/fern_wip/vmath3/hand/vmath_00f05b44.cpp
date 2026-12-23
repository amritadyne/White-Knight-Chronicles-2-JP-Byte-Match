/* Havok: a new scale, and what holds the old one scaled by the ratio. */
#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}

struct Scaled {
    int unk_0;
    float scale;
    char pad_8[24];
    hk_col f_20;
};
extern "C" void fn_00cc0324(void*, vf4);
extern "C" void fn_00f05b44(Scaled* a, float f) {
    float old = a->scale;
    a->scale = f;
    float r = f / old;
    fn_00cc0324(&a->f_20, hk_float(r));
}
