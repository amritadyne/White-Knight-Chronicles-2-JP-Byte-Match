#include "wkc2.h"

extern "C" {


struct unk_00b324f8_a0 {
    char pad_0[1596];
    u32 f_63c;
    u32 f_640;
};
void* fn_00b324f8(unk_00b324f8_a0* a0, int a1) {
    return (void*)((int)((int)(a1) * (int)((u32)(a0->f_63c) << 8)) + (int)(a0->f_640));
}

}
