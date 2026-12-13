#include "wkc2.h"

extern "C" {

int fn_00bcc110(int, int);

struct unk_00ca927c_a0 {
    char pad_0[8];
    u32 f_8;
};
int fn_00ca927c(unk_00ca927c_a0* a0, int a1, int a2) {
    int t0;
    t0 = fn_00bcc110((int)(a1), (int)(a2));
    a0->f_8 = (u32)(t0);
    return (int)(t0);
}

}
