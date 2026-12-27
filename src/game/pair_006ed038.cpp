#include "wkc2.h"


extern "C" {

void fn_0004ddf0(void*, u32, void*, float, float, float, float);

struct unk_006ed038_l;
struct unk_006ed038_l {
    char pad_0[56];
    u32 f_38;
};
struct unk_006ed038_a0 {
    char pad_0[39668];
    u32 f_1fc;
    char pad_200[278];
    u16 f_230;
};
struct unk_006ed038_a1 {
    char pad_0[404];
    u32 f_194;
};
void fn_006ed038(unk_006ed038_a0* a0, unk_006ed038_a1* a1, int a2) {
    unk_006ed038_l l;
    u32 v0;
    int v1;
    float v13;
    float v14;
    v0 = (u32)(a1->f_194);
    for (v1 = 0; v1 < 6; v1++) {
        if ((int)(a0->f_230) != (int)(v1 * 1)) {
            v13 = !(a2 == 0) ? (float)(1.0f) : (float)(0.6000000238418579f);
            v14 = (float)(v13);
        } else {
            v14 = (float)(1.0f);
        }
        fn_0004ddf0((void*)(a1), v0, (void*)((char*)((u32)(a0->f_1fc) + (u32)(v1 * 1))), (float)(v14), (float)(v14), (float)(v14), (float)(1.0f));
    }
}

}

