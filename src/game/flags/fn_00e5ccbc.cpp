#include "wkc2.h"

extern "C" {


struct unk_00e5ccbc_a0 {
    char pad_0[28];
    u16 f_1c;
    u16 f_1e;
};
struct unk_00e5ccbc_a2 {
    u32 f_0;
    u32 f_4;
};
void fn_00e5ccbc(unk_00e5ccbc_a0* a0, int a1, unk_00e5ccbc_a2* a2) {
    a2->f_4 = (u32)(a0->f_1e);
    a2->f_0 = (u32)(a0->f_1c + 52);
}

}
