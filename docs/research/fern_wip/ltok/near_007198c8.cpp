// flags -O2
#include "wkc2.h"

extern "C" {

void fn_0004fb48(void*, void*, int, float, float, float, int);
int fn_0004ff0c(void*, void*, int, float);
bool fn_006ac28c(u32, void*, int, float);

struct unk_007198c8_g5368;
struct unk_007198c8_g5368 {
    char pad_0[44];
    float f_2c;
};
struct unk_007198c8_a0 {
    char pad_0[44];
    u32 f_2c;
    char pad_30[156];
    u32 f_cc;
};
struct unk_007198c8_a2 {
    char pad_0[404];
    u32 f_194;
};
extern unk_007198c8_g5368 g_007198c8_0;
int fn_007198c8(unk_007198c8_a0* a0, int a1, unk_007198c8_a2* a2) {
    int t2;
    int t3;
    u32 v0;
    v0 = (u32)(a2->f_194);
    if ((int)(a0->f_cc) == (int)(1)) {
        fn_0004fb48((void*)(a2), (void*)(v0), (int)(1065), (float)(0.0f), (float)(1.0f), (float)((&g_007198c8_0)->f_2c), (int)(4));
        fn_0004fb48((void*)(a2), (void*)(v0), (int)(1320), (float)(0.0f), (float)(1.0f), (float)((&g_007198c8_0)->f_2c), (int)(4));
        a0->f_cc = (u32)(2);
        return (int)(2);
    }
    if ((int)(a0->f_cc) != (int)(2)) {
        if ((int)(a0->f_cc) != (int)(3)) {
            return (int)(2);
        }
        a0->f_cc = (u32)(1);
        t2 = fn_006ac28c((u32)(a0->f_2c), (void*)(v0), (int)(1065), (float)(0.0f));
        return (int)(((u32)((int)(-__builtin_abs((int)((u32)(t2) ^ 0x18))) >> 31) & 0xfffffffe) + 3);
    }
    t3 = fn_0004ff0c((void*)(a2), (void*)(v0), (int)(1065), (float)(0.0f));
    if ((int)((u32)(t3) & 0xff) != (int)(0)) {
        return (int)(2);
    }
    a0->f_cc = (u32)(3);
    return (int)(2);
}

}
