#include "wkc2.h"

extern "C" {


struct unk_00b5adc0_a0 {
    char pad_0[8];
    u32 f_8;
};
void* fn_00b5adc0(unk_00b5adc0_a0* a0, int a1) {
    if ((u32)(a0->f_8) > (u32)(a1)) {
        __asm__ volatile ("tw 31,1,1");
    }
    return (void*)(a0->f_8);
}

}
