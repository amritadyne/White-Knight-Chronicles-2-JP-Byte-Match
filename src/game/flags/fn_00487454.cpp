#include "wkc2.h"

extern "C" {


struct unk_00487454_a0 {
    u8 f_0;
    u8 f_1;
    u8 f_2;
    char pad_3[9];
    u32 f_c;
    char pad_10[216];
    u32 f_e8;
    char pad_ec[216];
    u32 f_1c4;
    char pad_1c8[36];
    u32 f_1ec;
};
void* fn_00487454(unk_00487454_a0* a0) {
    if ((int)(a0->f_2) != (int)(0)) {
        return (void*)(a0->f_1ec);
    }
    if ((int)(a0->f_1) == (int)(0)) {
        if ((int)(a0->f_0) == (int)(0)) {
            return (void*)(a0->f_c);
        }
        return (void*)(a0->f_e8);
    }
    return (void*)(a0->f_1c4);
}

}
