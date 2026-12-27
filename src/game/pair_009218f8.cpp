#include "wkc2.h"


extern "C" {

void fn_00bc89e0(void*, void*, u32);

struct unk_009218f8_a0 {
    char pad_0[120];
    u32 f_694;
    u32 f_698;
    u32 f_69c; u32 f_x;
    bool f_6b0;
};
struct unk_009218f8_a1 {
    char pad_0[404];
    u32 f_194;
};
int fn_009218f8(unk_009218f8_a0* a0, u32 a1) {
    u32 v0;
    int v2; int v1;
    if ((int)(a1) != (int)(0)) {
        v0 = (u32)(((unk_009218f8_a1*)(a1))->f_194);
        if ((int)(a0->f_6b0) == (int)(0)) {
            return (int)(1);
        }
        fn_00bc89e0((void*)(a1), (void*)(v0), (u32)(a0->f_694));
        for (v2 = 0; v2 < 3; v2++) { fn_00bc89e0((void*)(a1), (void*)(v0), (u32)((char*)a0->f_698 + (int)(v2) * 1)); }
        for (v1 = 0; v1 < 3; v1++) {
            fn_00bc89e0((void*)(a1), (void*)(v0), (u32)((char*)a0->f_69c + (int)(v1) * 1));
            fn_00bc89e0((void*)(a1), (void*)(v0), (u32)((char*)a0->f_x + (int)(v1) * 1));
        }
        a0->f_6b0 = (u8)(0);
        return (int)(1);
    }
    return (int)(0);
}

}

