#include "wkc2.h"

extern "C" {

int fn_00041b4c(void*);

struct bits_002162d8 {
    u32 p0 : 9;
    bool b9 : 1;
    u32 p10 : 9;
    u32 b19 : 1;
    u32 p20 : 12;
};
struct unk_002162d8_gm48c0_1fc {
    char pad_0[212];
    bits_002162d8 f_d4;
};
struct unk_002162d8_gm48c0 {
    char pad_0[508];
    unk_002162d8_gm48c0_1fc* f_1fc;
};
extern unk_002162d8_gm48c0 g_002162d8_0;
int fn_002162d8(void* a0, int a1) {
    if (a1 > 0) {
        int t0 = fn_00041b4c(a0);
        if (!g_002162d8_0.f_1fc->f_d4.b9) {
            g_002162d8_0.f_1fc->f_d4.b19 = t0 != 0;
        }
        return 1;
    }
    return 0;
}
}
