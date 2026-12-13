#include "wkc2.h"

extern "C" {


struct unk_00b6323c_a0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[28];
    u32 f_30;
};
void* fn_00b6323c(unk_00b6323c_a0* a0, int a1) {
    return (void*)((char*)((char*)((char*)a0 + (int)(a0->f_30)) + (int)(a0->f_10)) + (int)((int)((u32)(a1) << 6) - (int)((u32)(a1) << 4)));
}

}
