#include "wkc2.h"


extern "C" {
void fn_0004fbe4(void*, void*, int, float, float, int);
int fn_0004ff0c(void*, void*, int);
static void __attribute__((noinline)) stub_00762750(void* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_00762160(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
struct unk_00763bd8_g67a4;
struct unk_00763bd8_a0_24;
struct unk_00763bd8_g67a4 {
    char pad_0[12];
    float f_1c;
};
struct unk_00763bd8_a0_24 {
    char pad_0[14716];
    u32 f_397c;
};
struct unk_00763bd8_a0 {
    char pad_0[70480];
    unk_00763bd8_a0_24* f_24;
    char pad_28[264];
    u32 f_178cc;
};
struct unk_00763bd8_a2 {
    char pad_0[404];
    u32 f_194;
};
extern unk_00763bd8_g67a4 g_00763bd8_0;
int fn_00763bd8(unk_00763bd8_a0* a0, int a1, unk_00763bd8_a2* a2, int a3) {
    int t2;
    u32 v0;
    v0 = (u32)(a2->f_194);
    stub_00762750((void*)(a0), (void*)(a2), (int)(a3));
    stub_00762160((void*)(a0), (void*)(a2));
    if ((int)(a0->f_178cc) == (int)(1)) {
        fn_0004fbe4((void*)(a2), (void*)(v0), (int)(914), (float)(1.0f), (float)((&g_00763bd8_0)->f_1c), (int)(4));
        a0->f_178cc = (u32)(2);
        return (int)(2);
    }
    if ((int)(a0->f_178cc) != (int)(2)) {
        if ((int)(a0->f_178cc) == (int)(3)) {
            a0->f_178cc = (u32)(1);
            return (int)(((((u32)(a0->f_24->f_397c) ^ 0x3)) != 0 ? 1 : 3));
        }
    } else {
        t2 = fn_0004ff0c((void*)(a2), (void*)(v0), (int)(914));
        if ((int)((u32)(t2) & 0xff) == (int)(0)) {
            a0->f_178cc = (u32)(3);
            return (int)(2);
        }
    }
    return (int)(2);
}
}
