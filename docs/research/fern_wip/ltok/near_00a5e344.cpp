// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_00a3fc2c(u32);

struct unk_00a5e344_l;
struct unk_00a5e344_l {
    char pad_0[48];
    void* f_30;
};
struct unk_00a5e344_a0 {
    char pad_0[4];
    u32 f_4;
};
int fn_00a5e344(unk_00a5e344_a0* a0) {
    int t0;
    unk_00a5e344_l l;
    l.f_30 = (void*)(a0);
    if ((int)(a0) == (int)(0)) {
        return (int)(-21);
    }
    if ((int)(a0->f_4) == (int)(0)) {
        return (int)(-21);
    }
    a0->f_4 = (u32)(0);
    t0 = fn_00a3fc2c((u32)((u32)((&l.f_30)) & 0xfffffff0));
    if ((int)(t0) == (int)(0)) {
        return (int)(0);
    }
    return (int)(-21);
}

}
