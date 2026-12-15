#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00968670(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void fn_0097e214(void*, int);

struct unk_00968764_a0 {
    char pad_0[12];
    u32 f_c;
    char pad_10[32];
    u32 f_30;
};
struct unk_00968764_a1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual void vf8();
    virtual void vf9();
    virtual void vf10();
    virtual void vf11();
    virtual void vf12();
    virtual void vf13();
    virtual void vf14();
    virtual void vf15(void*, int);
};
int fn_00968764(unk_00968764_a0* a0, unk_00968764_a1* a1) {
    int t2;
    u32 v0;
    int v3;
    int v6;
    v0 = (u32)(a0->f_c);
    if ((int)(a1) != (int)(0)) {
        if ((int)(v0) != (int)(0)) {
            a0->f_30 = (u32)(3);
            a1->vf15((void*)(v0), (int)(16));
            fn_0097e214((void*)(v0), (int)(2));
            t2 = stub_00968670((void*)(a0), (void*)(v0));
            v3 = (int)((u32)((u32)(__builtin_abs((int)(t2)) + -1) >> 31) ^ 0x1);
        } else {
            v3 = (int)(0);
        }
        v6 = (int)(v3);
    } else {
        v6 = (int)(0);
    }
    return (int)(v6);
}

}
