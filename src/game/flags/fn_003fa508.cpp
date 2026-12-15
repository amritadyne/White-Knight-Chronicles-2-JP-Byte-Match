#include "wkc2.h"

extern "C" {


struct unk_003fa508_a0_4;
struct unk_003fa508_a0_4 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    char pad_c[16];
    u8 f_1c;
};
struct unk_003fa508_a0 {
    char pad_0[4];
    unk_003fa508_a0_4* f_4;
};
int fn_003fa508(unk_003fa508_a0* a0, int a1) {
    int v0;
    int v2;
    void* v4;
    int v6;
    int v8;
    if ((int)(a0->f_4->f_0) != (int)(a1)) {
        if ((int)(a0->f_4->f_4) != (int)(a1)) {
            if ((int)(a0->f_4->f_8) != (int)(a1)) {
                v2 = (int)(3);
                v4 = (void*)((&a0->f_4->f_1c));
                for (v0 = 0; v0 < 24; v0++) {
                    if ((int)(FIELD(u32, v4, 0)) == (int)(a1)) {
                        return (int)(v2);
                    }
                    v2 = (int)(v2 + 1);
                    v4 = (void*)((char*)v4 + 4);
                }
                return (int)(-1);
            }
            v6 = (int)(2);
        } else {
            v6 = (int)(1);
        }
        v8 = (int)(v6);
    } else {
        v8 = (int)(0);
    }
    return (int)(v8);
}

}
