#include "wkc2.h"

extern "C" {


struct unk_00b60adc_a0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[48];
    u32 f_44;
};
void* fn_00b60adc(unk_00b60adc_a0* a0, int a1) {
    return (void*)((char*)((char*)a0 + (int)(FIELD(u32, (char*)((char*)((char*)a0 + (int)((u32)(a1) << 2)) + (int)(a0->f_44)) + (int)(a0->f_10), 0))) + (int)(a0->f_10));
}

}
