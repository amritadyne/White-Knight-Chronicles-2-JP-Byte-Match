#include "wkc2.h"

extern "C" {

int fn_006abb80(u32);
int fn_006abbd8(u32);
int fn_006abc30(u32);
void fn_006bc2d0(u32, u32);

struct unk_007c80f4_g6eb8_1;
struct unk_007c80f4_g6eb8_2;
struct unk_007c80f4_g6eb8_3;
struct unk_007c80f4_g6eb8;
struct unk_007c80f4_g6eb8_1 {
    char pad_0[44];
    u32 f_2c;
};
struct unk_007c80f4_g6eb8_2 {
    char pad_0[36];
    u32 f_24;
};
struct unk_007c80f4_g6eb8_3 {
    char pad_0[40];
    u32 f_28;
};
struct unk_007c80f4_g6eb8 {
    char pad_0[32];
    u32 f_20;
};
struct unk_007c80f4_a0 {
    char pad_0[36];
    u32 f_24;
};
extern unk_007c80f4_g6eb8 g_007c80f4_0;
void fn_007c80f4(unk_007c80f4_a0* a0) {
    int t0;
    int t2;
    int t3;
    t0 = fn_006abb80((u32)(a0->f_24));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        fn_006bc2d0((u32)(a0->f_24), (u32)((&g_007c80f4_0)->f_20));
        return;
    }
    t2 = fn_006abbd8((u32)(a0->f_24));
    if ((int)((u32)(t2) & 0xff) == (int)(0)) {
        t3 = fn_006abc30((u32)(a0->f_24));
        if ((int)((u32)(t3) & 0xff) == (int)(0)) {
            fn_006bc2d0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c80f4_0), 44)));
            return;
        }
        fn_006bc2d0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c80f4_0), 40)));
        return;
    }
    fn_006bc2d0((u32)(a0->f_24), (u32)(FIELD(u32, (&g_007c80f4_0), 36)));
}

}
