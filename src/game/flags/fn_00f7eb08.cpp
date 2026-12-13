#include "wkc2.h"

extern "C" {


struct unk_00f7eb08_a0 {
    char pad_0[40];
    u32 f_28;
};
int fn_00f7eb08(unk_00f7eb08_a0* a0, int a1) {
    return (int)(((u32)(__builtin_abs((int)((u32)(((int)(a1) - (int)((int)((u32)(a1) / (u32)(a0->f_28)) * (int)(a0->f_28))) + 1) ^ (u32)(a0->f_28))) + -1) >> 31) + 3);
}

}
