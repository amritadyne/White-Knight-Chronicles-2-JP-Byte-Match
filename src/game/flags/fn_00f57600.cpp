#include "wkc2.h"

extern "C" {


struct unk_00f57600_a0 {
    char pad_0[8];
    u32 f_8;
    u32 f_c;
    u32 f_10;
};
void* fn_00f57600(unk_00f57600_a0* a0, int a1) {
    return (void*)((int)((u32)((int)((int)(a1) + (int)(a0->f_8)) - (int)((int)((int)((int)(a1) + (int)(a0->f_8)) / (int)(a0->f_c)) * (int)(a0->f_c))) << 5) + (int)(a0->f_10));
}

}
