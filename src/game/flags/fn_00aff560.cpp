#include "wkc2.h"

extern "C" {


struct unk_00aff560_a0 {
    char pad_0[132];
    u32 f_84;
};
void fn_00aff560(unk_00aff560_a0* a0) {
    int v0;
    a0->f_84 = (u32)(0);
    for (v0 = 0; v0 < 20; v0++) {
        FIELD(u16, (char*)a0 + (int)(v0) * 2, 92) = (u16)(-1);
    }
}

}
