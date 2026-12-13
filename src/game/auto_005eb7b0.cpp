#include "wkc2.h"

extern "C" {


struct unk_005eb8d8_a0_1010;
struct unk_005eb8d8_a0_1010 {
    char pad_0[192];
    u32 f_c0;
};
struct unk_005eb8d8_a0 {
    char pad_0[4112];
    unk_005eb8d8_a0_1010* f_1010;
    char pad_1014[412];
    u64 f_11b0;
};
int fn_005eb8d8(unk_005eb8d8_a0* a0) {
    if (a0->f_1010 != 0) {
        if (a0->f_1010->f_c0 != 4) return 0;
        return (int)((a0->f_11b0 >> 24) & 1);
    }
    return 0;
}

}
