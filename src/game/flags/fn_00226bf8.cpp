#include "wkc2.h"

extern "C" {

int fn_00158474(void*);
int fn_0015a1d8(void*, u32, u32, u32);

struct unk_00226bf8_a1_14;
struct unk_00226bf8_a1_14 {
    char pad_0[4];
    u32 f_4;
    u32 f_8;
};
struct unk_00226bf8_a1 {
    char pad_0[20];
    unk_00226bf8_a1_14* f_14;
};
int fn_00226bf8(void* a0, unk_00226bf8_a1* a1) {
    int t0;
    unk_00226bf8_a1_14* v0;
    v0 = (unk_00226bf8_a1_14*)(a1->f_14);
    if ((int)(a0) != (int)(0)) {
        t0 = fn_00158474((void*)(a0));
        if ((int)((u32)(t0) & 0xff) == (int)(0)) {
            return (int)(0);
        }
        fn_0015a1d8((void*)(a0), (u32)(v0->f_4), (u32)((u32)(v0->f_8) & 0x1), (u32)(((u32)(v0->f_8) >> 1) & 0x1));
        return (int)(1);
    }
    return (int)(0);
}

}
