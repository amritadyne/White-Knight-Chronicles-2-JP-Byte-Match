#include "wkc2.h"

extern "C" {


struct unk_005f3d44_a0_1010;
struct unk_005f3d44_a0_1010 {
    char pad_0[192];
    u32 f_c0;
};
struct unk_005f3d44_a0 {
    char pad_0[4112];
    unk_005f3d44_a0_1010* f_1010;
    char pad_1014[412];
    u64 f_11b0;
};
int fn_005f3d44(unk_005f3d44_a0* a0) {
    if ((int)(a0->f_1010) != (int)(0)) {
        if ((int)(a0->f_1010->f_c0) != (int)(4)) {
            return (int)(0);
        }
        return (int)((u64)(s64)(int)a0->f_11b0 >> 63);
    }
    return (int)(0);
}

}
