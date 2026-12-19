#include "wkc2.h"

extern "C" {


struct unk_00330e78_a0 {
    char pad_0[4];
    u32 f_4;
    char pad_8[48];
    u8 f_38;
};
void* fn_00330e78(unk_00330e78_a0* a0) {
    if ((int)(a0->f_38) != (int)(1)) {
        return (void*)(0);
    }
    return (void*)(a0->f_4);
}

}
