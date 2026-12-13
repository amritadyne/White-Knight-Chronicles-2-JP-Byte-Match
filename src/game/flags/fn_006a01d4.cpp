#include "wkc2.h"

extern "C" {

int fn_0069dc4c(void*, int, int);

struct unk_006a01d4_a0_24;
struct unk_006a01d4_a0_24 {
    char pad_0[4324];
    u32 f_10e4;
};
struct unk_006a01d4_a0 {
    char pad_0[36];
    unk_006a01d4_a0_24* f_24;
    char pad_28[152];
    u32 f_c0;
};
int fn_006a01d4(unk_006a01d4_a0* a0, int a1, int a2, int a3) {
    int t0;
    if ((int)(a0->f_24) != (int)(0)) {
        if ((int)(a3) != (int)(0)) {
            a0->f_c0 = (u32)((u32)(a0->f_c0) & 0x7fffffff);
            t0 = fn_0069dc4c((void*)(a0->f_24), (int)(5), (int)(0));
            a0->f_24->f_10e4 = (u32)(0);
        }
    }
    return (int)(1);
}

}
