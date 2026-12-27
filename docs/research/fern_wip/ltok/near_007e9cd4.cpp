// flags -O2
#include "wkc2.h"

extern "C" {

int fn_0007a2cc(void*, void*, void*, int, int, int, int, int);
void* fn_001684d8(u32, int);
int fn_00bc2f30(void*, int, int);

struct unk_007e9cd4_g735c;
struct unk_007e9cd4_g737c;
struct unk_007e9cd4_g74a8;
struct unk_007e9cd4_g737c_0;
struct unk_007e9cd4_g735c {
    char pad_0[160];
    u8 f_a0;
    char pad_a1[7];
    void* f_a8;
    u32 f_ac;
    u32 f_b0;
    u32 f_b4;
    u32 f_b8;
    u32 f_bc;
    u32 f_c0;
    u32 f_c4;
};
struct unk_007e9cd4_g737c {
    unk_007e9cd4_g737c_0* f_0;
};
struct unk_007e9cd4_g74a8 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
struct unk_007e9cd4_g737c_0 {
    char pad_0[4];
    u32 f_4;
};
struct unk_007e9cd4_a0 {
    char pad_0[4874];
    u8 f_130a;
};
extern unk_007e9cd4_g735c g_007e9cd4_0;
extern unk_007e9cd4_g74a8 g_007e9cd4_1;
extern char g_007e9cd4_2[];
extern unk_007e9cd4_g737c g_007e9cd4_3;
extern char g_007e9cd4_4[];
void* fn_007e9cd4(unk_007e9cd4_a0* a0) {
    void* t0;
    u32 v0;
    u32 v1;
    u32 v2;
    void* v3;
    if ((int)((int)(signed char)(FIELD(u8, (&(&g_007e9cd4_0)->f_a0), 0))) == (int)(0)) {
        (&g_007e9cd4_0)->f_ac = (u32)(6);
        (&g_007e9cd4_0)->f_b4 = (u32)((int)(signed char)(FIELD(u8, (&(&g_007e9cd4_0)->f_a0), 0)));
        (&g_007e9cd4_0)->f_b0 = (u32)((int)(signed char)(FIELD(u8, (&(&g_007e9cd4_0)->f_a0), 0)));
        (&g_007e9cd4_0)->f_a8 = (void*)(g_007e9cd4_2);
        v0 = (u32)((&g_007e9cd4_1)->f_c);
        v1 = (u32)((&g_007e9cd4_1)->f_8);
        v2 = (u32)((&g_007e9cd4_1)->f_4);
        (&g_007e9cd4_0)->f_b8 = (u32)((&g_007e9cd4_1)->f_0);
        (&g_007e9cd4_0)->f_bc = (u32)(v2);
        (&g_007e9cd4_0)->f_c0 = (u32)(v1);
        (&g_007e9cd4_0)->f_c4 = (u32)(v0);
        v3 = (void*)((&(&g_007e9cd4_0)->f_a0));
        FIELD(u8, v3, 0) = (u8)(1);
    }
    t0 = fn_001684d8((u32)((&g_007e9cd4_3)->f_0->f_4), (int)(10000));
    ((u32*)(&(&g_007e9cd4_0)->f_b4))[0] = (u32)((int)(FIELD(float, t0, 172) * 10.0f));
    fn_00bc2f30((void*)((&a0->f_130a)), (int)(0), (int)(64));
    fn_0007a2cc((void*)((&a0->f_130a)), (void*)(g_007e9cd4_4), (void*)((&(&g_007e9cd4_0)->f_a8)), (int)(0), (int)(0), (int)(123), (int)(125), (int)(58));
    return (void*)((&a0->f_130a));
}

}
