#include "wkc2.h"

extern "C" {

void fn_00bc4b40(void*, void*, u32);

struct unk_001c36dc_a0 {
    char pad_0[12];
    u16 f_c;
    u16 f_e;
    u16 f_10;
    u16 f_12;
    u16 f_14;
    u16 f_16;
};
void fn_001c36dc(unk_001c36dc_a0* a0) {
    fn_00bc4b40((void*)((char*)a0 + (int)(a0->f_14)), (void*)((char*)a0 + (int)(a0->f_10)), (u32)(((u32)(a0->f_c) << 4) & 0xffff0));
    fn_00bc4b40((void*)((char*)a0 + (int)(a0->f_16)), (void*)((char*)a0 + (int)(a0->f_12)), (u32)(((u32)(a0->f_e) << 4) & 0xffff0));
}

}
