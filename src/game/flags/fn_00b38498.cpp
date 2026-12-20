#include "wkc2.h"

extern "C" {

int fn_0105b1c8(void);

struct unk_00b38498_a0 {
    char pad_0[24];
    u8 f_18;
};
void fn_00b38498(unk_00b38498_a0* a0) {
    int t0;
    if ((int)(a0->f_18) != (int)(0)) {
        t0 = fn_0105b1c8();
    }
    a0->f_18 = (u8)(0);
}

}
