#include "wkc2.h"

extern "C" {

int fn_001cf564(void*, void*);

struct unk_007e7924_a0_10e0;
struct unk_007e7924_a0_10e0 {
    char pad_0[1980];
    u32 f_7bc;
};
struct unk_007e7924_a0 {
    char pad_0[4320];
    unk_007e7924_a0_10e0* f_10e0;
};
int fn_007e7924(unk_007e7924_a0* a0, void* a1) {
    int t0;
    if ((int)(a0->f_10e0) != (int)(0)) {
        a0->f_10e0->f_7bc = (u32)((u32)(a0->f_10e0->f_7bc) | 0x40000000);
        t0 = fn_001cf564((void*)(a0->f_10e0), (void*)(a1));
        a0->f_10e0->f_7bc = (u32)((((u32)((((u32)(a0->f_10e0->f_7bc) << 1) | ((u32)(a0->f_10e0->f_7bc) >> 31)) & 0x7fffffff) << 31) | ((u32)((((u32)(a0->f_10e0->f_7bc) << 1) | ((u32)(a0->f_10e0->f_7bc) >> 31)) & 0x7fffffff) >> 1)) & 0xffffffff);
    }
    return (int)(1);
}

}
