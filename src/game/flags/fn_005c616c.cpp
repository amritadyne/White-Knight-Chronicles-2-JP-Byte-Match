#include "wkc2.h"

extern "C" {


struct unk_005c616c_a0 {
    u32 f_0;
    u16 f_4;
    u8 f_6;
    u8 f_7;
};
struct unk_005c616c_a1 {
    u32 f_0;
    u16 f_4;
    u8 f_6;
    u8 f_7;
};
void fn_005c616c(unk_005c616c_a0* a0, unk_005c616c_a1* a1) {
    a0->f_0 = (u32)(a1->f_0);
    a0->f_4 = (u16)(a1->f_4);
    a0->f_6 = (u8)(a1->f_6);
    a0->f_7 = (u8)(a1->f_7);
}

}
