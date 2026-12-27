#include "wkc2.h"

extern "C" {

int fn_0005a600(void*, void*, int, int);
int fn_0005a71c(void*, void*, int, int, int);

struct unk_0078dc3c_a0 {
    char pad_0[352];
    u32 f_160;
    u32 f_164;
    u32 f_168;
    u32 f_16c;
    int f_170;
    u32 f_174;
    u32 f_178;
    u32 f_17c;
    u32 f_180;
    u32 f_184;
    bool f_188;
};
struct unk_0078dc3c_a1 {
    char pad_0[404];
    u32 f_194;
};
void fn_0078dc3c(unk_0078dc3c_a0* a0, unk_0078dc3c_a1* a1) {
    int t0;
    int t1;
    int t2;
    int t3;
    int t4;
    int t5;
    int t7;
    int t6;
    int t9;
    int v3;
    void* v0 = (void*)(a1->f_194);
    if ((int)(a0->f_188) == (int)(0)) {
        a0->f_160 = (u32)((fn_0005a600((void*)(a1), (void*)(v0), (100), (int)(830))));
        t1 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2730), ((int)(3)), (int)(830));
        a0->f_164 = (u32)(t1);
        __typeof__((int)(3)) r_0 = (int)(3); int x_1 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2727), r_0, (int)(830));
        t2 = x_1;
        a0->f_168 = (u32)(t2);
        t3 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2733), (int)(2), (int)(830));
        a0->f_16c = (u32)(t3);
        t4 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2380), (int)(6), (int)(830));
        a0->f_170 = (u32)(t4);
        t5 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2785), (int)(5), (int)(830));
        a0->f_174 = (int)(t5);
        t6 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2665), (int)(2), (int)(830));
        a0->f_178 = (u32)(t6);
        t7 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2755), (int)(2), (830));
        a0->f_180 = (u32)(t7);
        a0->f_184 = ((fn_0005a71c((void*)(a1), (void*)(v0), (int)(2757), (int)(3), (int)(830)))); u32 x_0 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2421), (int)(6), (int)(830));
        t9 = x_0;
        a0->f_17c = (u32)(t9);
        a0->f_188 = (u8)(1);
        v3 = (int)(t9);} else {
        v3 = (int)(a1);
    }
    return;
}

}
