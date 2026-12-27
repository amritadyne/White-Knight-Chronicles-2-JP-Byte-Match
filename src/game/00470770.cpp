#include "wkc2.h"
extern "C" {
int fn_00038f84(void*);
int fn_00038fc0(void*, void*, int);
int fn_0003928c(void*, void*);
int fn_000394a4(void*, void*);
int fn_00039a08(void*);
int fn_0037a360(void*);
void* fn_0037a3c4(void*, int);
static void __attribute__((noinline)) stub_0046ff64(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern char g_014fab7c[];
extern char g_0142b60c[];
struct fm_00470770_a0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    void* f_c;
    void* f_10;
    void* f_14;
    void* f_18;
    char pad_1c[224];
    void* f_20;
};
extern "C" int fn_00470770(fm_00470770_a0* a0, void* a1, void* a2, u32 a3) {
    int t0;
    void* t6;
    char l[2096] __attribute__((aligned(8)));
    if ((int)(a1) != (int)(0)) {
        if ((int)(a2) != (int)(0)) {
            if ((int)(a3) == (int)(0)) {
                return (int)(0);
            }
            t0 = fn_0037a360((void*)(a1));
            if ((int)((u32)(t0) & 0xff) == (int)(0)) {
                return (int)(0);
            }
            stub_0046ff64((void*)(a0));
            a0->f_10 = (void*)((char*)a0 + 256);
            a0->f_14 = (void*)((char*)a0 + 328);
            a0->f_18 = (void*)((char*)a0 + 400);
            a0->f_20 = (void*)(a1);
            a0->f_c = (void*)(a1);
            a0->f_0 = (u32)(0);
            a0->f_4 = (u32)(0);
            a0->f_8 = (u32)(0);
            FIELD(void*, g_014fab7c, 0) = (void*)(a0);
            fn_00038f84((void*)((&l)));
            fn_00038f84((void*)((&l)));
            fn_000394a4((void*)((&l)), (void*)(g_0142b60c));
            fn_00038fc0((void*)((&l)), (void*)(a2), (int)((int)a3));
            t6 = fn_0037a3c4((void*)(a1), (int)(1));
            fn_0003928c((void*)((&l)), (void*)(t6));
            fn_00039a08((void*)((&l)));
            a0->f_18 = (void*)(0);
            FIELD(void*, g_014fab7c, 0) = (void*)(0);
            a0->f_4 = (u32)(0);
            a0->f_8 = (u32)(0);
            a0->f_c = (void*)(0);
            a0->f_10 = (void*)(0);
            a0->f_14 = (void*)(0);
            a0->f_0 = (u32)(0);
            return (int)(1);
        }
    }
    return (int)(0);
}
}
