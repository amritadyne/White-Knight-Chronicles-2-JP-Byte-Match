#include "wkc2.h"

extern "C" {

int fn_0005a600(void*, void*, int, int);
int fn_0005a71c(void*, void*, int, int, int);

struct unk_0078dc3c_a0 {
    char pad_0[75776];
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
extern "C" void fn_006d597c(unk_0078dc3c_a0* a0, unk_0078dc3c_a1* a1) {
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
        a0->f_160 = (u32)((fn_0005a600((void*)(a1), (void*)(v0), (100), (int)(650))));
        t1 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(1418), (int)(6), (int)(650));
        a0->f_164 = (u32)(t1);
        int r_0 = 6; int x_1 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(1409), r_0, (int)(650));
        t2 = x_1;
        a0->f_168 = (u32)(t2);
        t3 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(1421), (int)(2), (int)(650));
        a0->f_16c = (u32)(t3);
        t4 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(1423), (int)(7), (int)(650));
        a0->f_170 = (u32)(t4);
        t5 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(1699), (int)(7), (int)(650));
        a0->f_174 = (int)(t5);
        t6 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(1584), (int)(7), (int)(650));
        a0->f_178 = (u32)(t6);
        t7 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2134), (int)(7), (650));
        a0->f_17c = (u32)(t7);
        a0->f_180 = ((fn_0005a71c((void*)(a1), (void*)(v0), (int)(2638), (int)(7), (int)(650)))); u32 x_0 = fn_0005a71c((void*)(a1), (void*)(v0), (int)(2170), (int)(7), (int)(650));
        t9 = x_0;
        a0->f_184 = (u32)(t9);
        a0->f_188 = (u8)(1);
        v3 = (int)(t9);} else {
        v3 = (int)(a1);
    }
    return;
}

}

