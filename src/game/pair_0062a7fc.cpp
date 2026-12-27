#include "wkc2.h"
extern "C" { void fn_00044044(void*, void*, int, float);

int fn_000438ac(void*, void*);
void fn_0004fbe4_2(void*, void*, u32, float, float, int, void*);
void fn_0004fbe4(void*, void*, u32, float, float, int);
int fn_0004fff4(void*, void*, u32);
void fn_00050414(void*, void*, u32, int, float, int);
static void __attribute__((noinline)) stub_0062a380(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
int fn_005f3d7c(u32, u32, int);

struct unk_0062a7fc_g21e4;
struct unk_0062a7fc_g21e4 {
    float f_0;
};
struct unk_0062a7fc_a0 {
    char pad_0[36];
    u32 f_24;
    char pad_28[92];
    u32 f_80;
    char pad_84[12];
    u32 f_90;
};
struct unk_0062a7fc_a2 {
    char pad_0[404];
    u32 f_194;
};
struct unk_0062a7fc_a3 {
    char pad_0[4];
    u32 f_4;
};
extern unk_0062a7fc_g21e4 g_0062a7fc_0;
int fn_0062a7fc(unk_0062a7fc_a0* a0, int a1, unk_0062a7fc_a2* a2, unk_0062a7fc_a3* a3) {
    int t0;
    int t1;
    int t3;
    void* v0;
    int v1;
    if ((int)(a2) != (int)(0)) {
        v0 = (void*)(a2->f_194);
        t0 = fn_000438ac((void*)(a2), (void*)(a0));
        if (!((int)((u32)(t0) & 0xff) == (int)(0))) {
            fn_00050414((void*)(a2), (void*)(v0), (u32)(a0->f_80), (int)(91), (float)(0.15000000596046448f), (int)(4));
            fn_0004fbe4((void*)(a2), (void*)(v0), (u32)(a0->f_80), (float)(0.0f), (float)(0.25f), (int)(8));
            fn_0004fbe4((void*)(a2), (void*)(v0), (u32)(a0->f_90), (float)(0.0f), (float)((&g_0062a7fc_0)->f_0), (int)(4));
            fn_00044044((void*)(a2), (void*)(v0), 142, 1.0f);
            return (int)(4);
        } else {
            t1 = fn_0004fff4((void*)(a2), (void*)(v0), (u32)(a0->f_80));
            if ((int)((u32)(t1) & 0xff) == (int)(0)) {
                stub_0062a380((void*)(a0), (void*)(a2));
                t3 = fn_005f3d7c((u32)(a0->f_24), (u32)(a3->f_4), (int)(0));
                v1 = (int)(5);
            } else {
                v1 = (int)(4);
            }
            return (int)(v1);
        }
    }
    return (int)(1);
}
}
