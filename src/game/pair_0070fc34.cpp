#include "wkc2.h"

extern "C" {

int fn_000210fc(void*, u32);
void fn_0004dfc8(void*, void*, u32, int, int);
void fn_006ac27c(void*, int);
void fn_006ac2a0(void*, int);
int fn_006b0c34(void*, int, u32, int);

struct unk_0070fc34_g51cc;
struct unk_0070fc34_g51f4;
struct unk_0070fc34_a0_28;
struct unk_0070fc34_g51cc_0;
struct unk_0070fc34_g51cc {
    unk_0070fc34_g51cc_0* f_0;
};
struct unk_0070fc34_g51f4 {
    u32 f_0;
};
struct unk_0070fc34_a0_28 {
    char pad_0[14568];
    u32 f_38e8;
};
struct unk_0070fc34_g51cc_0 {
    char pad_0[120];
    int f_78;
};
struct unk_0070fc34_a0 {
    char pad_0[40];
    unk_0070fc34_a0_28* f_28;
    char pad_2c[308];
    u32 f_160;
    u32 f_164;
    char pad_168[16];
    bool f_178;
    char pad_179[182193];
    u8 f_2c92a;
};
struct unk_0070fc34_a2 {
    char pad_0[404];
    u32 f_194;
};
struct unk_0070fc34_a3 {
    char pad_0[4];
    u32 f_4;
};
extern unk_0070fc34_g51cc g_0070fc34_0;
extern unk_0070fc34_g51f4 g_0070fc34_1;
int fn_0070fc34(unk_0070fc34_a0* a0, u32 a1, unk_0070fc34_a2* a2, unsigned a3_) { u32 x_0;
    int v0;
    void* v8;
    u32 v9;
    void* v13;
    v0 = (u32)((&g_0070fc34_0)->f_0->f_78);
    v13 = (void*)(a2->f_194);
    if ((int)(a0->f_178) == (int)(0)) {
        if ((int)(a0->f_2c92a) == (int)(0)) {
            if ((int)(a0->f_160) != (int)(1)) {
                if ((int)(a0->f_160) != (int)(2)) {
                    if ((int)(a0->f_160) == (int)(3)) {
                        a0->f_160 = (int)(1);
                        return (int)(5);
                    }
                    return (int)(4);
                }
                a0->f_160 = (u32)(3);
                return (int)(4);
            }
            a0->f_160 = (u32)(2);
            return (int)(4);
        } else { int x_1 = a2->f_194;
            v8 = (void*)(x_1);
            a0->f_2c92a = (u8)(a0->f_178);
            v9 = (u32)(a0->f_164);
            fn_0004dfc8((void*)(a2), (void*)(v8), (u32)(v9), (int)(1), (int)(0));
            fn_006b0c34((void*)(a0->f_28), (int)((int)a0->f_28->f_38e8), (u32)(((unk_0070fc34_a3*)a3_)->f_4), (int)(3));
            fn_006ac27c((void*)(a0->f_28), (int)(24));
            fn_006ac2a0((void*)(a0->f_28), (int)(27));}
        return (int)(5);
    }
    a0->f_178 = (u8)(0);
    fn_000210fc((void*)(v0), (u32)((&g_0070fc34_1)->f_0)); x_0 = a0->f_164;
    fn_0004dfc8((void*)(a2), (void*)(v13), (u32)(x_0), (int)(1), (int)(0));
    fn_006b0c34((void*)(a0->f_28), (int)((int)a0->f_28->f_38e8), (u32)(((unk_0070fc34_a3*)a3_)->f_4), (s8)(3));
    fn_006ac27c((void*)(a0->f_28), (int)(24));
    fn_006ac2a0((void*)(a0->f_28), (int)(27));
    return (int)(4);}

}
