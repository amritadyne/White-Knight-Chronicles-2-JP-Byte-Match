#include "wkc2.h"


extern "C" {

int fn_000438ac(void*, void*);
void fn_0004daa4(void*, void*, u32, void*, void*);
void fn_0004e4d4(void*, void*, u32, int, int);
void fn_0004fbe4_2(void*, void*, u32, float, float, int);
void fn_0004fbe4(void*, void*, u32, float, float, int, void*);
int fn_0004fff4(void*, void*, u32, int);
void fn_00050414(void*, void*, u32, int, float, int);
int fn_005f49e8(u32, int, int, int);

struct unk_00669734_g28c4;
struct unk_00669734_g28c4 {
    float f_0;
};
struct unk_00669734_a0 {
    char pad_0[36];
    u32 f_24;
    char pad_28[232];
    u16 f_74;
    u16 f_76;
    char pad_78[4];
    u32 f_7c;
    u32 f_80;
    char pad_84[8];
    u32 f_8c;
};
struct unk_00669734_a2 {
    char pad_0[404];
    u32 f_194;
};
extern unk_00669734_g28c4 g_00669734_0;
int fn_00669734(unk_00669734_a0* a0, int a1, unk_00669734_a2* a2) {
    int t0;
    int t1;
    int t5;
    u32 v0;
    int v1;
    if ((int)(a2) != (int)(0)) {
        v0 = (u32)(a2->f_194);
        t0 = fn_000438ac((void*)(a2), (void*)(a0));
        if (!((int)((u32)(t0) & 0xff) == (int)(0))) {
            fn_00050414((void*)(a2), (void*)(v0), (u32)(a0->f_7c), (int)(111), (float)(0.15000000596046448f), (int)(4));
            fn_0004fbe4_2((void*)(a2), (void*)(v0), (u32)(a0->f_7c), (float)(1.0f), (float)(0.25f), (int)(8));
            return (int)(2);
        } else {
            t1 = fn_0004fff4((void*)(a2), (void*)(v0), (u32)(a0->f_7c), (int)(111));
            if ((int)((u32)(t1) & 0xff) == (int)(0)) {
                fn_0004daa4((void*)(a2), (void*)(v0), (u32)(a0->f_80), (void*)((&a0->f_74)), (void*)((&a0->f_76)));
                fn_0004e4d4((void*)(a2), (void*)(v0), (u32)(a0->f_8c), (int)((int)(short)(a0->f_74 + -28)), (int)((int)(short)(a0->f_76 + 28)));
                fn_0004fbe4_2((void*)(a2), (void*)(v0), (u32)(a0->f_8c), (float)(1.0f), (float)((&g_00669734_0)->f_0), (int)(4));
                v1 = (int)(3);
            } else {
                v1 = (int)(2);
            }
            return (int)(v1);
        }
    }
    return (int)(1);
}

}

