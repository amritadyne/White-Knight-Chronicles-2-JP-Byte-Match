#include "wkc2.h"

extern "C" {

void* fn_00141a78(void*, int, int, int);

struct unk_000fd6fc_a0 {
    char pad_0[856012];
    u32 f_d0fcc;
    char pad_d0fd0[1248];
    u8 f_d14b0;
};
int fn_000fd6fc(unk_000fd6fc_a0* a0, int a1, int a2) {
    void* t0;
    u32 v0;
    int v1;
    int v2;
    t0 = fn_00141a78((void*)((&a0->f_d14b0)), (int)(a1), (int)(a2), (int)(1));
    if ((int)(t0) != (int)(0)) {
        v0 = (u32)(FIELD(u32, t0, 8));
        if ((int)(a0->f_d0fcc) != (int)(0)) {
            v1 = (int)(a0->f_d0fcc + 21216);
        } else {
            v1 = (int)(0);
        }
        v2 = (int)((u32)((u32)(__builtin_abs((int)((u32)(v0) ^ (u32)(FIELD(u32, v1, 20928)))) + -1) >> 31) ^ 0x1);
    } else {
        v2 = (int)(0);
    }
    return (int)(v2);
}

}
