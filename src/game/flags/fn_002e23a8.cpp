#include "wkc2.h"

extern "C" {


struct unk_002e23a8_a0 {
    char pad_0[48];
    u32 f_30;
    u8 f_34;
};
void* fn_002e23a8(unk_002e23a8_a0* a0) {
    return (void*)((u32)(a0->f_30) & (u32)((int)(-__builtin_abs((int)((u32)((&a0->f_34)) ^ (u32)(a0->f_30)))) >> 31));
}

}
