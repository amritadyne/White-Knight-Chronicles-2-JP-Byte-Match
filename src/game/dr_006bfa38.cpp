#include "wkc2.h"

extern "C" {

void fn_0004c510(void*, void*, int, int);
void fn_0004dfc8(void*, void*, void*, int, int);
void fn_0004e2b8(void*, void*, int, int);
int fn_0004ec5c(void*, void*, int, int, u32, int);
int fn_0004ee0c(void*, void*, int, int, void*, int);
void fn_0004fb3c(void*, void*, int, float, float, float, int);
void fn_0004fe94(void*, void*, int, float);
int fn_00bc2ee0(void*, void*, int);

struct unk_006bfa38_l;
struct unk_006bfa38_g41fc;
struct unk_006bfa38_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    char pad_end[684];
};
struct unk_006bfa38_g41fc {
    char pad_0[536];
    u8 f_218;
};
struct unk_006bfa38_a0 {
    char pad_0[1000];
    u8 f_3e8;
    char pad_3e9[4211];
    u8 f_145c;
};
unk_006bfa38_g41fc g_006bfa38_0;
struct Tb { int v[170]; };
int fn_006bfa38(unk_006bfa38_a0* a0, vector float q0, vector float q1, vector float q2, vector float q3, vector float q4, vector float q5, vector float q6, vector float q7, vector float q8, vector float q9, vector float q10, vector float q11) {
    int t0;
    unk_006bfa38_l l;
    u32 v0;
    u32 v1;
    u32 v5;
    void* v13;
    u32 v47;
    void* v55;
    int v87;
    if ((int)((&a0->f_3e8)) != (int)(0)) {
        v0 = (u32)(((u32*)(&a0->f_3e8))[102]);
        v1 = (u32)(((u32*)(&a0->f_3e8))[101]);
        int a[170]; fn_00bc2ee0(a, (&(&g_006bfa38_0)->f_218), 680);
        int b[4] = { 1401, 1393, 1329, -1 };
        for (int* p = a; *p != -1; p++) fn_0004dfc8((void*)(&a0->f_3e8), (void*)(v1), (void*)(*p), 1, 0);
        for (int* p = b; *p != -1; p++) fn_0004dfc8((void*)(&a0->f_3e8), (void*)(v0), (void*)(*p), 1, 0);
#undef a
        fn_0004fe94((void*)((&a0->f_3e8)), (void*)(v1), (int)(88), (float)(0.0f));
        fn_0004fe94((void*)((&a0->f_3e8)), (void*)(v1), (int)(590), (float)(0.0f));
        fn_0004fe94((void*)((&a0->f_3e8)), (void*)(v1), (int)(1697), (float)(0.0f));
        fn_0004fe94((void*)((&a0->f_3e8)), (void*)(v1), (int)(1651), (float)(0.0f));
        fn_0004fe94((void*)((&a0->f_3e8)), (void*)(v1), (int)(1642), (float)(0.0f));
        fn_0004fe94((void*)((&a0->f_3e8)), (void*)(v1), (int)(1401), (float)(0.0f));
        fn_0004fe94((void*)((&a0->f_3e8)), (void*)(v1), (int)(1719), (float)(0.0f));
        fn_0004c510((void*)((&a0->f_3e8)), (void*)(v1), (int)(1329), (int)(7));
        fn_0004fb3c((void*)((&a0->f_3e8)), (void*)(v1), (int)(1644), (float)(0.0f), (float)(1.0f), (float)(0.30000001192092896f), (int)(8));
        fn_0004ec5c((void*)((&a0->f_3e8)), (void*)(v1), (int)(87), (int)(0), (u32)(268435968), (int)(1));
        fn_0004ee0c((void*)((&a0->f_3e8)), (void*)(v1), (int)(87), (int)(0), (void*)((&a0->f_145c)), (int)(0));
        fn_0004fe94((void*)((&a0->f_3e8)), (void*)(v1), (int)(85), (float)(1.0f));
        fn_0004c510((void*)((&a0->f_3e8)), (void*)(v1), (int)(1617), (int)(4));
        fn_0004dfc8((void*)((&a0->f_3e8)), (void*)(v1), (void*)(1614), (int)(2), (int)(1));
        fn_0004e2b8((void*)((&a0->f_3e8)), (void*)(v1), (int)(1614), (int)(3));
        fn_0004dfc8((void*)((&a0->f_3e8)), (void*)(v1), (void*)(1622), (int)(2), (int)(1));
        fn_0004e2b8((void*)((&a0->f_3e8)), (void*)(v1), (int)(1622), (int)(3));
        fn_0004dfc8((void*)((&a0->f_3e8)), (void*)(v1), (void*)(1653), (int)(2), (int)(1));
        fn_0004e2b8((void*)((&a0->f_3e8)), (void*)(v1), (int)(1653), (int)(3));
        fn_0004dfc8((void*)((&a0->f_3e8)), (void*)(v1), (void*)(522), (int)(2), (int)(1));
        fn_0004e2b8((void*)((&a0->f_3e8)), (void*)(v1), (int)(522), (int)(2));
        fn_0004dfc8((void*)((&a0->f_3e8)), (void*)(v1), (void*)(1323), (int)(2), (int)(1));
        fn_0004e2b8((void*)((&a0->f_3e8)), (void*)(v1), (int)(1323), (int)(2));
        fn_0004dfc8((void*)((&a0->f_3e8)), (void*)(v1), (void*)(1491), (int)(2), (int)(1));
        fn_0004e2b8((void*)((&a0->f_3e8)), (void*)(v1), (int)(1491), (int)(2));
        v87 = (int)(1);
    } else {
        v87 = (int)(0);
    }
    return (int)(v87);
}

}
