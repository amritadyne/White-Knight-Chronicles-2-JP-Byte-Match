// flags -O2
#include "wkc2.h"

extern "C" {

int fn_0007a2cc(void*, void*, void*, int, int, int, int, int);
void* fn_001684d8(u32, int);
int fn_00bc2f30(void*, int, int);

struct unk_007ec934_g735c;
struct unk_007ec934_g737c;
struct unk_007ec934_g74a8;
struct unk_007ec934_g737c_0;
struct unk_007ec934_g735c {
    char pad_0[216];
    u8 f_d8;
    char pad_d9[7];
    void* f_e0;
    u32 f_e4;
    u32 f_e8;
    u32 f_ec;
    u32 f_f0;
    u32 f_f4;
    u32 f_f8;
    u32 f_fc;
};
struct unk_007ec934_g737c {
    unk_007ec934_g737c_0* f_0;
};
struct unk_007ec934_g74a8 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
struct unk_007ec934_g737c_0 {
    char pad_0[4];
    u32 f_4;
};
struct unk_007ec934_a0 {
    char pad_0[4938];
    u8 f_134a;
};
extern unk_007ec934_g735c g_007ec934_0;
extern unk_007ec934_g74a8 g_007ec934_1;
extern char g_007ec934_2[];
extern unk_007ec934_g737c g_007ec934_3;
extern char g_007ec934_4[];
void* fn_007ec934(unk_007ec934_a0* a0) {
    void* t0;
    u32 v0;
    u32 v1;
    u32 v2;
    void* v3;
    if ((int)((int)(signed char)(FIELD(u8, (&(&g_007ec934_0)->f_d8), 0))) == (int)(0)) {
        (&g_007ec934_0)->f_e4 = (u32)(6);
        (&g_007ec934_0)->f_ec = (u32)((int)(signed char)(FIELD(u8, (&(&g_007ec934_0)->f_d8), 0)));
        (&g_007ec934_0)->f_e8 = (u32)((int)(signed char)(FIELD(u8, (&(&g_007ec934_0)->f_d8), 0)));
        (&g_007ec934_0)->f_e0 = (void*)(g_007ec934_2);
        v0 = (u32)((&g_007ec934_1)->f_c);
        v1 = (u32)((&g_007ec934_1)->f_8);
        v2 = (u32)((&g_007ec934_1)->f_4);
        (&g_007ec934_0)->f_f0 = (u32)((&g_007ec934_1)->f_0);
        (&g_007ec934_0)->f_f4 = (u32)(v2);
        (&g_007ec934_0)->f_f8 = (u32)(v1);
        (&g_007ec934_0)->f_fc = (u32)(v0);
        v3 = (void*)((&(&g_007ec934_0)->f_d8));
        FIELD(u8, v3, 0) = (u8)(1);
    }
    t0 = fn_001684d8((u32)((&g_007ec934_3)->f_0->f_4), (int)(10000));
    ((u32*)(&(&g_007ec934_0)->f_ec))[0] = (u32)((int)(FIELD(float, t0, 176) * 10.0f));
    fn_00bc2f30((void*)((&a0->f_134a)), (int)(0), (int)(64));
    fn_0007a2cc((void*)((&a0->f_134a)), (void*)(g_007ec934_4), (void*)((&(&g_007ec934_0)->f_e0)), (int)(0), (int)(0), (int)(123), (int)(125), (int)(58));
    return (void*)((&a0->f_134a));
}

}
