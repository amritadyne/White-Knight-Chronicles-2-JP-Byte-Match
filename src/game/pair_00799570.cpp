#include "wkc2.h"


extern "C" {

void fn_0004fbe4(void*, void*, int, float, float, int);
int fn_0004ff0c(void*, void*, int);
static void __attribute__((noinline)) stub_00798fe0(void* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_00797f4c(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

struct unk_00799570_g6cec;
struct unk_00799570_a0_24;
struct unk_00799570_g6cec {
    char pad_0[8];
    float f_c;
};
struct unk_00799570_a0_24 {
    char pad_0[14716];
    u32 f_397c;
};
struct unk_00799570_a0 {
    char pad_0[36];
    unk_00799570_a0_24* f_24;
    char pad_28[200];
    u32 f_134;
    char pad_138[1];
    u8 f_139;
};
struct unk_00799570_a2 {
    char pad_0[404];
    u32 f_194;
};
extern unk_00799570_g6cec g_00799570_0;
int fn_00799570(unk_00799570_a0* a0, int a1, unk_00799570_a2* a2, void* a3) {
    int t3;
    u32 v0;
    if ((int)(a2) != (int)(0)) {
        v0 = (u32)(a2->f_194);
        stub_00798fe0((void*)(a0), (void*)(a2), (void*)(a3));
        stub_00797f4c((void*)(a0), (void*)(a2));
        if ((int)(a0->f_134) == (int)(1)) {
            fn_0004fbe4((void*)(a2), (void*)(v0), (int)(2345), (float)(1.0f), (float)((&g_00799570_0)->f_c), (int)(4));
            a0->f_134 = (u32)(2);
            return (int)(2);
        }
        if ((int)(a0->f_134) != (int)(2)) {
            if ((int)(a0->f_134) != (int)(3)) {
                return (int)(2);
            }
            a0->f_134 = (u32)(1);
            
            return (int)(((((u32)(a0->f_24->f_397c) ^ 0x2e)) != 0 ? 1 : 3));
        }
        t3 = fn_0004ff0c((void*)(a2), (void*)(v0), (int)(2345));
        if ((int)((u32)(t3) & 0xff) != (int)(0)) {
            return (int)(2);
        }
        a0->f_134 = (u32)(3);
        return (int)(2);
    }
    return (int)(2);
}

}

