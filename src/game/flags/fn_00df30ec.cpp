#include "wkc2.h"

extern "C" {

int fn_00dfab38(u32, void*, int);

struct unk_00df30ec_l;
struct unk_00df30ec_a0_8;
struct unk_00df30ec_l {
    void* f_0;
};
struct unk_00df30ec_a0_8 {
    char pad_0[116];
    u32 f_74;
};
struct unk_00df30ec_a0 {
    char pad_0[8];
    unk_00df30ec_a0_8* f_8;
    char pad_c[4];
    u32 f_10;
};
void fn_00df30ec(unk_00df30ec_a0* a0) {
    int t0;
    unk_00df30ec_l l;
    if ((int)(a0->f_8) != (int)(0)) {
        if ((int)(a0->f_10) != (int)(0)) {
            l.f_0 = (void*)(a0);
            t0 = fn_00dfab38((u32)(a0->f_8->f_74), (void*)((&l)), (int)(1));
        }
    }
}

}
