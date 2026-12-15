#include "wkc2.h"

extern "C" {

int fn_00053060(void*, u32, u32);
int fn_007e6394(void*, int, int);
int fn_007e8b7c(u32, u32, int);

struct unk_007ff080_a0 {
    char pad_0[36];
    u32 f_24;
    char pad_28[76];
    u32 f_74;
    u32 f_78;
    u32 f_7c;
};
struct unk_007ff080_a2 {
    char pad_0[404];
    u32 f_194;
};
struct unk_007ff080_a3 {
    char pad_0[4];
    u32 f_4;
};
int fn_007ff080(unk_007ff080_a0* a0, int a1, unk_007ff080_a2* a2, unk_007ff080_a3* a3) {
    int t0;
    int t4;
    u32 v0;
    int v1;
    if ((int)(a2) != (int)(0)) {
        v0 = (u32)(a2->f_194);
        t0 = fn_00053060((void*)(a2), (u32)(v0), (u32)(a0->f_74));
        for (v1 = 0; v1 < 2; v1++) {
            fn_00053060((void*)(a2), (u32)(v0), (u32)((char*)a0->f_7c + (int)(v1) * 1));
        }
        fn_00053060((void*)(a2), (u32)(v0), (u32)(a0->f_78));
        if ((int)(a0->f_24) != (int)(0)) {
            if ((int)(a3) != (int)(0)) {
                fn_007e6394((void*)(a0->f_24), (int)(0), (int)(1));
                t4 = fn_007e8b7c((u32)(a0->f_24), (u32)(a3->f_4), (int)(2));
            }
        }
    }
    return (int)(1);
}

}
