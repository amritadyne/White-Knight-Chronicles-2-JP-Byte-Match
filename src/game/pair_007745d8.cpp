#include "wkc2.h"

extern "C" {

void fn_006bc2d0(u32, u32);

struct unk_007745d8_g62f0_1;
struct unk_007745d8_g62f0_2;
struct unk_007745d8_g62f0_3;
struct unk_007745d8_g62f0_4;
struct unk_007745d8_g62f0_5;
struct unk_007745d8_g62f0_6;
struct unk_007745d8_g62f0_7;
struct unk_007745d8_g62f0_8;
struct unk_007745d8_g62f0_9;
struct unk_007745d8_g62f0;
struct unk_007745d8_g62f4;
struct unk_007745d8_g62f4_0;
struct unk_007745d8_g62f0_1 {
    u32 f_0;
};
struct unk_007745d8_g62f0_2 {
    char pad_0[36];
    u32 f_24;
};
struct unk_007745d8_g62f0_3 {
    char pad_0[20];
    u32 f_14;
};
struct unk_007745d8_g62f0_4 {
    char pad_0[16];
    u32 f_10;
};
struct unk_007745d8_g62f0_5 {
    char pad_0[24];
    int f_18;
};
struct unk_007745d8_g62f0_6 {
    char pad_0[28];
    u32 f_1c;
};
struct unk_007745d8_g62f0_7 {
    char pad_0[4];
    u32 f_4;
};
struct unk_007745d8_g62f0_8 {
    char pad_0[32];
    u32 f_20;
};
struct unk_007745d8_g62f0_9 {
    char pad_0[8];
    u32 f_8;
};
struct unk_007745d8_g62f0 {
    char pad_0[12];
    u32 f_c;
};
struct unk_007745d8_g62f4 {
    unk_007745d8_g62f4_0* f_0;
};
struct unk_007745d8_g62f4_0 {
    char pad_0[128];
    u32 f_80;
};
struct unk_007745d8_a0 {
    char pad_0[40];
    u32 f_28;
    char pad_2c[760];
    u32 f_324;
    char pad_328[96132];
    s16 f_17aac;
};
extern unk_007745d8_g62f0 g_007745d8_0;
extern unk_007745d8_g62f4 g_007745d8_1;
void fn_007745d8(unk_007745d8_a0* a0) {
    if ((int)((int)(short)(a0->f_17aac)) != (int)(0)) {
        if ((int)((int)(short)(a0->f_17aac)) != (int)(3)) {
            if ((int)(a0->f_324) != (int)(1)) {
                if ((int)(a0->f_324) != (int)(2)) {
                    if ((int)(a0->f_324) != (int)(5)) {
                        if ((int)(a0->f_324) != (int)(9)) {
                            if ((int)(a0->f_324) != (int)(4)) {
                                return;
                            } int x_1 = a0->f_28;
                            fn_006bc2d0((u32)(x_1), (u32)(FIELD(u32, (&g_007745d8_0), 36)));
                            return;}
                        fn_006bc2d0((u32)(a0->f_28), (u32)(FIELD(u32, (&g_007745d8_0), 32)));
                        return;
                    }
                    fn_006bc2d0((u32)(a0->f_28), (u32)(FIELD(u32, (&g_007745d8_0), 28)));
                    return;
                }
                fn_006bc2d0((u32)(a0->f_28), (u32)(FIELD(u32, (&g_007745d8_0), 24)));
                return;
            }
            fn_006bc2d0((u32)(a0->f_28), (u32)(FIELD(u32, (&g_007745d8_0), 20)));
            return;
        }
        if ((int)(a0->f_324) != (int)(7)) { __typeof__(a0->f_324) x_0 = a0->f_324;
            if ((int)(x_0) != (int)(8)) {
                if ((int)(FIELD(u32, (int)((&g_007745d8_1)->f_0->f_80) + 851968, 9184)) != (int)(0)) {
                    fn_006bc2d0((u32)(a0->f_28), (u32)((&g_007745d8_0)->f_c));
                    return;
                }
                fn_006bc2d0((u32)(a0->f_28), (u32)(FIELD(u32, (&g_007745d8_0), 16)));
                return;
            }
            fn_006bc2d0((u32)(a0->f_28), (u32)(FIELD(u32, (&g_007745d8_0), 8)));
            return;}
        fn_006bc2d0((u32)(a0->f_28), (u32)(FIELD(u32, (&g_007745d8_0), 4)));
        return;
    }
    fn_006bc2d0((u32)(a0->f_28), (int)(FIELD(u32, (&g_007745d8_0), 0)));
}

}
