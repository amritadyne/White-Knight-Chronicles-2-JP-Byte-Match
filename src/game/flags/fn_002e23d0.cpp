#include "wkc2.h"

extern "C" {


struct unk_002e23d0_a1 {
    char pad_0[48];
    u32 f_30;
};
void* fn_002e23d0(int a0, unk_002e23d0_a1* a1) {
    return (void*)((u32)(a1->f_30) & (u32)((int)(-__builtin_abs((int)((u32)(a0 + 52) ^ (u32)(a1->f_30)))) >> 31));
}

}
