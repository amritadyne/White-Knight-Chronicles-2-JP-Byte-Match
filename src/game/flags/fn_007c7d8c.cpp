#include "wkc2.h"

extern "C" {

int fn_0004ee0c(void*, void*, int, int, void*, u32);
int fn_006abb80(u32);
int fn_006abbd8(u32);
int fn_006abc30(u32);
void* fn_006ae4f0(u32, u32);

struct unk_007c7d8c_g6eb8_1;
struct unk_007c7d8c_g6eb8_2;
struct unk_007c7d8c_g6eb8_3;
struct unk_007c7d8c_g6eb8;
struct unk_007c7d8c_g6eb8_1 {
    char pad_0[24];
    u32 f_18;
    u32 f_1c;
};
struct unk_007c7d8c_g6eb8_2 {
    char pad_0[8];
    u32 f_8;
    u32 f_c;
};
struct unk_007c7d8c_g6eb8_3 {
    char pad_0[16];
    u32 f_10;
    u32 f_14;
};
struct unk_007c7d8c_g6eb8 {
    u32 f_0;
    u32 f_4;
};
struct unk_007c7d8c_a0 {
    char pad_0[36];
    u32 f_24;
};
struct unk_007c7d8c_a1 {
    char pad_0[404];
    u32 f_194;
};
extern unk_007c7d8c_g6eb8 g_007c7d8c_0;
void fn_007c7d8c(unk_007c7d8c_a0* a0, unk_007c7d8c_a1* a1) {
    int t0;
    void* t1;
    void* t3;
    int t5;
    int t6;
    void* t7;
    void* t9;
    void* t11;
    void* t13;
    void* t15;
    void* t17;
    u32 v0;
    v0 = (u32)(a1->f_194);
    t0 = fn_006abb80((u32)(a0->f_24));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        t1 = fn_006ae4f0((u32)(a0->f_24), (u32)((&g_007c7d8c_0)->f_0));
        fn_0004ee0c((void*)(a1), (void*)(v0), (int)(2527), (int)(0), (void*)(t1), (u32)(268435968));
        t3 = fn_006ae4f0((u32)(a0->f_24), (u32)((&g_007c7d8c_0)->f_4));
        fn_0004ee0c((void*)(a1), (void*)(v0), (int)(2515), (int)(0), (void*)(t3), (u32)(268435968));
        return;
    }
    t5 = fn_006abbd8((u32)(a0->f_24));
    if ((int)((u32)(t5) & 0xff) == (int)(0)) {
        t6 = fn_006abc30((u32)(a0->f_24));
        if ((int)((u32)(t6) & 0xff) == (int)(0)) {
            t7 = fn_006ae4f0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c7d8c_0), 24)));
            fn_0004ee0c((void*)(a1), (void*)(v0), (int)(2527), (int)(0), (void*)(t7), (u32)(268435968));
            t9 = fn_006ae4f0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c7d8c_0), 28)));
            fn_0004ee0c((void*)(a1), (void*)(v0), (int)(2515), (int)(0), (void*)(t9), (u32)(268435968));
            return;
        }
        t11 = fn_006ae4f0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c7d8c_0), 16)));
        fn_0004ee0c((void*)(a1), (void*)(v0), (int)(2527), (int)(0), (void*)(t11), (u32)(268435968));
        t13 = fn_006ae4f0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c7d8c_0), 20)));
        fn_0004ee0c((void*)(a1), (void*)(v0), (int)(2515), (int)(0), (void*)(t13), (u32)(268435968));
        return;
    }
    t15 = fn_006ae4f0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c7d8c_0), 8)));
    fn_0004ee0c((void*)(a1), (void*)(v0), (int)(2527), (int)(0), (void*)(t15), (u32)(268435968));
    t17 = fn_006ae4f0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c7d8c_0), 12)));
    fn_0004ee0c((void*)(a1), (void*)(v0), (int)(2515), (int)(0), (void*)(t17), (u32)(268435968));
}

}
