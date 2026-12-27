// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_0004def4(void*, void*, u32, u32, float);

struct unk_00611f64_l;
struct unk_00611f64_l {
    char pad_0[12];
    float f_c;
};
struct unk_00611f64_a0 {
    char pad_0[1340];
    u32 f_53c;
};
struct unk_00611f64_a1 {
    char pad_0[404];
    u32 f_194;
};
int fn_00611f64(unk_00611f64_a0* a0, unk_00611f64_a1* a1) {
    int t0;
    unk_00611f64_l l;
    int v0;
    if ((int)(a1) != (int)(0)) {
        t0 = fn_0004def4((void*)((&l)), (void*)(a1), (u32)(a1->f_194), (u32)(a0->f_53c), (float)(0.0f));
        v0 = (int)(t0);
    } else {
        v0 = (int)((&l));
    }
    return (int)(v0);
}

}
