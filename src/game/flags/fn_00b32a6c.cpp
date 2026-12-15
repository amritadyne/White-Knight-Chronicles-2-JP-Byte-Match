#include "wkc2.h"

extern "C" {

int fn_00bcc1d0(void*, void*);

struct unk_00b32a6c_a0_618;
struct unk_00b32a6c_a0_618 {
    u32 f_0;
    char pad_4[8];
    u32 f_c;
    char pad_10[4];
    u32 f_14;
};
struct unk_00b32a6c_a0 {
    char pad_0[1560];
    unk_00b32a6c_a0_618* f_618;
};
extern char g_00b32a6c_0[];
void fn_00b32a6c(unk_00b32a6c_a0* a0) {
    int t0;
    unk_00b32a6c_a0_618* v0;
    void* v2;
    a0->f_618->f_c = (u32)(a0->f_618->f_0);
    if ((int)(a0->f_618->f_14) != (int)(0)) {
        v0 = (unk_00b32a6c_a0_618*)(a0->f_618);
        t0 = fn_00bcc1d0((void*)(g_00b32a6c_0), (void*)(a0->f_618->f_14));
        v2 = (void*)(v0);
    } else {
        v2 = (void*)(a0->f_618);
    }
    FIELD(u32, v2, 20) = (u32)(0);
}

}
