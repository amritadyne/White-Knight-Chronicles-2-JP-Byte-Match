#include "wkc2.h"

extern "C" {

int fn_0002e5ec(void*, u32, int);

struct unk_005e12e8_a0 {
    char pad_0[36];
    u32 f_24;
};
u32 fn_005e12e8(unk_005e12e8_a0* a0, int a1) {
    int t2;
    void* v0;
    void* v1;
    void* v2;
    int v5;
    int v11;
    int v16;
    int v20;
    if ((int)(a0) != (int)(0)) {
        if ((int)((int)((u32)(a1) << 2) + (int)(a0->f_24)) != (int)(0)) {
            if ((int)(FIELD(u32, (int)((u32)(a1) << 2) + (int)(a0->f_24), 0)) != (int)(0)) {
                if ((int)(FIELD(u32, FIELD(u32, (int)((u32)(a1) << 2) + (int)(a0->f_24), 0), 16)) != (int)(0)) {
                    v0 = (void*)((int)((u32)(a1) << 2) + (int)(a0->f_24));
                    v1 = (void*)(FIELD(u32, (int)((u32)(a1) << 2) + (int)(a0->f_24), 0));
                    v2 = (void*)(FIELD(u32, FIELD(u32, (int)((u32)(a1) << 2) + (int)(a0->f_24), 0), 16));
                    fn_0002e5ec((void*)(a0), (u32)(FIELD(u32, FIELD(u32, FIELD(u32, (int)((u32)(a1) << 2) + (int)(a0->f_24), 0), 16), 32)), (int)(1));
                    fn_0002e5ec((void*)(a0), (u32)(v2), (int)(1));
                    t2 = fn_0002e5ec((void*)(a0), (u32)(v1), (int)(1));
                    FIELD(u32, v0, 0) = (u32)(0);
                    v5 = (int)(1);
                } else {
                    v5 = (int)(0);
                }
                v11 = (int)(v5);
            } else {
                v11 = (int)(0);
            }
            v16 = (int)(v11);
        } else {
            v16 = (int)(0);
        }
        v20 = (int)(v16);
    } else {
        v20 = (int)(0);
    }
    return (u32)((u32)(v20) & 0x1);
}

}
