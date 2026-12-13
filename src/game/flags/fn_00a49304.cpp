#include "wkc2.h"

extern "C" {


struct unk_00a49304_a0 {
    char pad_0[8];
    u32 f_8;
    char pad_c[108];
    u32 f_78;
    char pad_7c[40];
    u32 f_a4;
};
u32 fn_00a49304(unk_00a49304_a0* a0) {
    int t0;
    int t1;
    int v0;
    if ((int)(a0) != (int)(0)) {
        if ((int)(a0->f_a4) != (int)(0)) {
            if ((u32)(a0->f_8) > (u32)(1)) {
                t0 = ((int (*)(u32))(a0->f_a4))((u32)(a0->f_78));
                if ((int)(t0) != (int)(0)) {
                    for (v0 = 0; v0 < 2; v0++) {
                        if ((int)(FIELD(u32, (char*)a0 + (int)(v0) * 4, 124)) != (int)(0)) {
                            if ((int)(FIELD(u32, a0, 0)) != (int)(FIELD(u32, FIELD(u32, (char*)a0 + (int)(v0) * 4, 124), 8))) {
                                return (u32)((u32)(0) & 0x1);
                            }
                            t1 = ((int (*)(void*))(a0->f_a4))((void*)(FIELD(u32, (char*)a0 + (int)(v0) * 4, 124)));
                            if ((int)(t1) == (int)(0)) {
                                return (u32)((u32)(0) & 0x1);
                            }
                        }
                    }
                    return (u32)((u32)(1) & 0x1);
                }
            }
        }
    }
    return (u32)((u32)(0) & 0x1);
}

}
