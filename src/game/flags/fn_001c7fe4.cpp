#include "wkc2.h"

extern "C" {


struct unk_001c7fe4_a0 {
    char pad_0[12];
    void* f_c;
    u32 f_10;
    u32 f_14;
    char pad_18[2];
    u16 f_1a;
};
void* fn_001c7fe4(unk_001c7fe4_a0* a0) {
    a0->f_10 = (u32)(a0->f_14);
    a0->f_c = (void*)((char*)a0 + (int)(a0->f_1a));
    return (void*)((&a0->f_c));
}

}
