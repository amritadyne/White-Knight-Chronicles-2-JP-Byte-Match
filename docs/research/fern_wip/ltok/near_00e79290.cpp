// flags -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"

extern "C" {

bool fn_00e7b0b0(void*, void*, int, void*);

struct unk_00e79290_a1 {
    char pad_0[11];
    u8 f_b;
    char pad_c[4];
    u8 f_10;
};
int fn_00e79290(int a0, unk_00e79290_a1* a1, int a2, int a3, void* a4) {
    int t0;
    int v0;
    if ((int)((u32)(a1->f_b) & 0x20) == (int)(0)) {
        t0 = fn_00e7b0b0((void*)((&a1->f_10)), (void*)(a1), (int)(a2), (void*)(a4));
        v0 = (int)(t0);
    } else {
        v0 = (int)((&a1->f_10));
    }
    return (int)(v0);
}

}
